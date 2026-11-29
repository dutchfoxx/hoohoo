import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");

export function repoRoot() {
  return root;
}

/** Writable map storage (publish hosts often make public/ read-only). */
export function mapsDirs(base = root) {
  const dataDir = join(base, ".data");
  return {
    dataDir,
    mapsDir: join(dataDir, "maps"),
    tarPath: join(dataDir, "maps.tar.gz"),
    pendingMarker: join(dataDir, "maps", ".unpack-pending"),
    publicMapsDir: join(base, "public", "maps"),
    publicPlaceholder: join(base, "public", "maps", "placeholder.svg"),
    legacyTarPath: join(base, "scripts", "maps.tar.gz"),
  };
}