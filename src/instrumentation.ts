export const runtime = "nodejs";

export async function register() {
  if (process.env.NEXT_RUNTIME !== "nodejs") return;

  const { runMigrations } = await import("../scripts/migrate.mjs");
  await runMigrations().catch((error) => {
    console.error("migrate on startup:", error);
  });

  const { mapsNeedUnpack, ensureMapsReady } = await import("./lib/maps-ready.ts");
  if (mapsNeedUnpack()) {
    await ensureMapsReady().catch((error) => {
      console.error("maps unpack on startup:", error);
    });
  }
}