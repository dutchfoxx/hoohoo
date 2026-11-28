#!/usr/bin/env node
import { execSync } from "node:child_process";
import { mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { ensureMapsTar } from "./ensure-maps-tar.mjs";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const out = join(root, "public", "maps");
await ensureMapsTar();
mkdirSync(out, { recursive: true });
execSync(`tar -xzf "${join(root, "scripts", "maps.tar.gz")}" -C "${out}"`, { stdio: "inherit" });