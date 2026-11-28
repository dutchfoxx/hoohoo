#!/usr/bin/env node
import { existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { execSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const tarPath = join(root, "scripts", "maps.tar.gz");
const pin = readFileSync(join(root, "scripts", "maps-assets-pin.txt"), "utf8").trim();
const remote =
  process.env.MAPS_ASSETS_GIT_URL?.trim() ||
  "https://origin.cursor.com/git/xavier-bertrandias/the-snug.git";

export function ensureMapsTar() {
  if (existsSync(tarPath)) return;
  const scratch = join(root, ".cache", "maps-tar-fetch");
  rmSync(scratch, { recursive: true, force: true });
  mkdirSync(scratch, { recursive: true });
  try {
    execSync("git init -q", { cwd: scratch });
    execSync(`git remote add origin "${remote}"`, { cwd: scratch });
    execSync(`git fetch --depth 1 origin "${pin}"`, { cwd: scratch, stdio: "inherit" });
    const blob = execSync(`git show "FETCH_HEAD:scripts/maps.tar.gz"`, {
      cwd: scratch,
      encoding: "buffer",
      maxBuffer: 64 * 1024 * 1024,
    });
    writeFileSync(tarPath, blob);
  } finally {
    rmSync(scratch, { recursive: true, force: true });
  }
}