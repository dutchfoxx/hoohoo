import { existsSync, readdirSync } from "node:fs";
import { join } from "node:path";

const MIN_MAP_FILES = 50;

export function mapsStorageDir(): string {
  return join(process.cwd(), ".data", "maps");
}

function pendingMarker(): string {
  return join(mapsStorageDir(), ".unpack-pending");
}

export function mapsNeedUnpack(): boolean {
  const dir = mapsStorageDir();
  if (!existsSync(dir)) return true;
  if (existsSync(pendingMarker())) return true;
  try {
    const svgs = readdirSync(dir).filter((file) => file.endsWith(".svg") && file !== "placeholder.svg");
    return svgs.length < MIN_MAP_FILES;
  } catch {
    return true;
  }
}

let unpackFlight: Promise<void> | null = null;

export async function ensureMapsReady(): Promise<void> {
  if (!mapsNeedUnpack()) return;
  unpackFlight ??= (async () => {
    const { unpackLocalMapsTar } = await import("../../scripts/ensure-maps-tar.mjs");
    await unpackLocalMapsTar();
  })()
    .catch((error) => {
      console.error("ensureMapsReady:", error);
      throw error;
    })
    .finally(() => {
      unpackFlight = null;
    });
  await unpackFlight;
}