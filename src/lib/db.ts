import { readdir, readFile } from "node:fs/promises";
import { join } from "node:path";
import { PGlite } from "@electric-sql/pglite";
import pg from "pg";

type GlobalDb = typeof globalThis & {
  __snugPgPool?: pg.Pool;
  __snugPglite?: Promise<PGlite>;
  __snugPgliteQueue?: Promise<unknown>;
};

const databaseUrl = process.env.DATABASE_URL?.trim() ?? "";
const glob = globalThis as GlobalDb;

export async function sql<T = Record<string, unknown>>(
  text: string,
  params: unknown[] = [],
): Promise<T[]> {
  if (databaseUrl !== "") {
    glob.__snugPgPool ??= new pg.Pool({
      connectionString: databaseUrl,
      max: 5,
      connectionTimeoutMillis: 8_000,
      idleTimeoutMillis: 30_000,
    });
    return (await glob.__snugPgPool.query(text, params)).rows as T[];
  }
  glob.__snugPglite ??= startLocal().catch((error: unknown) => {
    glob.__snugPglite = undefined;
    throw error;
  });
  glob.__snugPgliteQueue ??= Promise.resolve();
  const run = async () => (await (await glob.__snugPglite!).query<T>(text, params)).rows;
  const next = glob.__snugPgliteQueue.then(run, run);
  glob.__snugPgliteQueue = next.then(
    () => undefined,
    () => undefined,
  );
  return await next;
}

async function startLocal(): Promise<PGlite> {
  const db = new PGlite();
  const dir = join(process.cwd(), "migrations");
  const files = (await readdir(dir).catch(() => [])).filter((file) => file.endsWith(".sql")).sort();
  for (const file of files) {
    await db.exec(await readFile(join(dir, file), "utf8"));
  }
  return db;
}
