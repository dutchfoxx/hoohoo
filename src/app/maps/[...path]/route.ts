import { existsSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { ensureMapsReady, mapsStorageDir } from "@/lib/maps-ready";

function mapFilePath(segments: string[]): string | null {
  if (segments.length !== 1) return null;
  const name = segments[0] ?? "";
  if (!/^[\w.-]+\.svg$/i.test(name) || name.includes("..")) return null;
  if (name.includes("/") || name.includes("\\")) return null;
  return join(mapsStorageDir(), name);
}

export async function GET(
  _request: Request,
  { params }: { params: Promise<{ path: string[] }> },
) {
  const { path: segments } = await params;
  const file = mapFilePath(segments);
  if (!file) return new Response("Not found", { status: 404 });

  try {
    await ensureMapsReady();
  } catch {
    return new Response("Maps are still loading. Try again in a moment.", { status: 503 });
  }

  if (!existsSync(file)) return new Response("Not found", { status: 404 });
  const body = await readFile(file, "utf8");
  return new Response(body, {
    headers: {
      "Content-Type": "image/svg+xml; charset=utf-8",
      "Cache-Control": "public, max-age=86400, immutable",
    },
  });
}