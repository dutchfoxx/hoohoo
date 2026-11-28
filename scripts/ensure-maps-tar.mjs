#!/usr/bin/env node
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const tarPath = join(root, "scripts", "maps.tar.gz");
const pinPath = join(root, "scripts", "maps-assets-pin.txt");
const DEFAULT_GIT = "https://origin.cursor.com/git/xavier-bertrandias/the-snug.git";

function parsePin(text) {
  const pin = {
    url: "",
    sha256: "",
    size: 0,
    ref: "maps-assets",
    git: DEFAULT_GIT,
    path: "scripts/maps.tar.gz",
  };
  for (const line of text.split("\n")) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) continue;
    const eq = trimmed.indexOf("=");
    if (eq < 0) continue;
    const key = trimmed.slice(0, eq).trim();
    const value = trimmed.slice(eq + 1).trim();
    if (key === "size") pin.size = Number(value) || 0;
    else if (key in pin) pin[key] = value;
  }
  return pin;
}

function verifyAndWrite(buf, expectedSha, expectedSize) {
  const sha = createHash("sha256").update(buf).digest("hex");
  if (expectedSha && sha !== expectedSha) {
    throw new Error(`maps.tar.gz sha256 mismatch (got ${sha}, expected ${expectedSha})`);
  }
  if (expectedSize > 0 && buf.length !== expectedSize) {
    throw new Error(`maps.tar.gz size mismatch (got ${buf.length}, expected ${expectedSize})`);
  }
  writeFileSync(tarPath, buf);
}

function buildAuthHeaders() {
  const headers = { "User-Agent": "the-snug-maps-fetch/1" };
  const token =
    process.env.MAPS_TAR_URL_AUTH?.trim() ||
    process.env.ORIGIN_ACCESS_TOKEN?.trim() ||
    process.env.MAPS_GIT_TOKEN?.trim() ||
    "";
  if (token) headers.Authorization = `Bearer ${token}`;
  return headers;
}

async function downloadUrl(url, pin) {
  const res = await fetch(url, { headers: buildAuthHeaders(), redirect: "follow" });
  if (!res.ok) {
    throw new Error(`maps tarball download failed (${res.status}): ${url}`);
  }
  const buf = Buffer.from(await res.arrayBuffer());
  verifyAndWrite(buf, pin.sha256, pin.size);
}

async function cloneViaIsomorphicGit(pin) {
  const [{ default: git }, { default: http }] = await Promise.all([
    import("isomorphic-git"),
    import("isomorphic-git/http/node"),
  ]);
  const fs = await import("node:fs");
  const scratch = join(root, ".cache", "maps-tar-fetch");
  rmSync(scratch, { recursive: true, force: true });
  mkdirSync(scratch, { recursive: true });
  const token =
    process.env.MAPS_GIT_TOKEN?.trim() ||
    process.env.ORIGIN_ACCESS_TOKEN?.trim() ||
  "";
  try {
    await git.clone({
      fs,
      http,
      dir: scratch,
      url: pin.git,
      ref: pin.ref,
      singleBranch: true,
      depth: 1,
      onAuth: () => (token ? { username: "x-access-token", password: token } : undefined),
    });
    const from = join(scratch, pin.path);
    if (!existsSync(from)) {
      throw new Error(`maps-assets tag has no ${pin.path}`);
    }
    const buf = readFileSync(from);
    verifyAndWrite(buf, pin.sha256, pin.size);
  } finally {
    rmSync(scratch, { recursive: true, force: true });
  }
}

export async function ensureMapsTar() {
  if (existsSync(tarPath)) return;
  const pin = parsePin(readFileSync(pinPath, "utf8"));
  const url = process.env.MAPS_TAR_URL?.trim() || pin.url.trim();
  const errors = [];
  if (url) {
    try {
      await downloadUrl(url, pin);
      return;
    } catch (error) {
      errors.push(`download: ${error instanceof Error ? error.message : error}`);
    }
  }
  try {
    await cloneViaIsomorphicGit(pin);
    return;
  } catch (error) {
    errors.push(`git-http: ${error instanceof Error ? error.message : error}`);
  }
  throw new Error(
    [
      "Could not fetch scripts/maps.tar.gz.",
      "Set MAPS_TAR_URL to a direct HTTPS URL, or ORIGIN_ACCESS_TOKEN / MAPS_GIT_TOKEN for maps-assets on Origin.",
      ...errors.map((line) => `- ${line}`),
    ].join("\n"),
  );
}