export const runtime = "nodejs";

export async function register() {
  const { existsSync } = await import("node:fs");
  const { join } = await import("node:path");
  const pending = existsSync(join(process.cwd(), "public", "maps", ".unpack-pending"));
  if (!pending) return;
  const { ensureMapsUnpacked } = await import("../scripts/ensure-maps-tar.mjs");
  await ensureMapsUnpacked();
}