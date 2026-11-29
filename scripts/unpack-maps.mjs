#!/usr/bin/env node
import { existsSync, mkdirSync } from "node:fs";
import { mapsDirs } from "./maps-paths.mjs";
import { ensureMapsTar } from "./ensure-maps-tar.mjs";

const paths = mapsDirs();

await ensureMapsTar();

if (!existsSync(paths.tarPath)) {
  process.exit(0);
}

const { execSync } = await import("node:child_process");
mkdirSync(paths.mapsDir, { recursive: true });
execSync(`tar -xzf "${paths.tarPath}" -C "${paths.mapsDir}"`, { stdio: "inherit" });