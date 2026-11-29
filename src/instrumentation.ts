export const runtime = "nodejs";

export async function register() {
  if (process.env.NEXT_RUNTIME !== "nodejs") return;

  const { runMigrations } = await import("../scripts/migrate.mjs");
  await runMigrations().catch((error) => {
    console.error("migrate on startup:", error);
  });

  const { existsSync } = await import("node:fs");
  const { join } = await import("node:path");
  const pending = existsSync(join(process.cwd(), "public", "maps", ".unpack-pending"));
  if (!pending) return;
  const { ensureMapsUnpacked } = await import("../scripts/ensure-maps-tar.mjs");
  await ensureMapsUnpacked().catch((error) => {
    console.error("maps unpack on startup:", error);
  });
}