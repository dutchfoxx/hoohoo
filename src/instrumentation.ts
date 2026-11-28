export async function register() {
  if (process.env.NEXT_RUNTIME !== "nodejs") return;
  const pending = await import("node:fs").then((fs) =>
    fs.existsSync(`${process.cwd()}/public/maps/.unpack-pending`),
  );
  if (!pending) return;
  const { ensureMapsUnpacked } = await import("../scripts/ensure-maps-tar.mjs");
  await ensureMapsUnpacked();
}