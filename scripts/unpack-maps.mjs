#!/usr/bin/env node
import { execSync } from "node:child_process";
import { existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { ensureMapsTar } from "./ensure-maps-tar.mjs";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const tarPath = join(root, "scripts", "maps.tar.gz");
const out = join(root, "public", "maps");

await ensureMapsTar();

if (!existsSync(tarPath)) {
  process.exit(0);
}

mkdirSync(out, { recursive: true });
execSync(`tar -xzf "${tarPath}" -C "${out}"`, { stdio: "inherit" });