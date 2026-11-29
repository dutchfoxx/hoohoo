#!/usr/bin/env node
import { createHash } from "node:crypto";
import { copyFileSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { mapsDirs, repoRoot } from "./maps-paths.mjs";

const root = repoRoot();
const paths = mapsDirs(root);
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

function readToken() {
  return (
    process.env.MAPS_GIT_TOKEN?.trim() ||
    process.env.ORIGIN_ACCESS_TOKEN?.trim() ||
    process.env.MAPS_TAR_URL_AUTH?.trim() ||
    process.env.GIT_TOKEN?.trim() ||
    ""
  );
}

function looksLikeArchiveUrl(url) {
  try {
    const { pathname } = new URL(url);
    return /\.(?:tar(?:\.(?:gz|xz|zst))?|tgz)(?:\?|$)/i.test(pathname);
  } catch {
    return false;
  }
}

function authHeadersFor(url) {
  const headers = { "User-Agent": "the-snug-maps-fetch/1" };
  const token = readToken();
  if (!token) return headers;
  let host = "";
  try {
    host = new URL(url).hostname;
  } catch {
    return headers;
  }
  if (host === "origin.cursor.com" || host.endsWith(".cursor.com")) {
    headers.Authorization = `Basic ${Buffer.from(`x-access-token:${token}`).toString("base64")}`;
  } else {
    headers.Authorization = `Bearer ${token}`;
  }
  return headers;
}

function verifyAndWrite(buf, expectedSha, expectedSize) {
  const sha = createHash("sha256").update(buf).digest("hex");
  if (expectedSha && sha !== expectedSha) {
    throw new Error(`maps.tar.gz sha256 mismatch (got ${sha}, expected ${expectedSha})`);
  }
  if (expectedSize > 0 && buf.length !== expectedSize) {
    throw new Error(`maps.tar.gz size mismatch (got ${buf.length}, expected ${expectedSize})`);
  }
  mkdirSync(paths.dataDir, { recursive: true });
  writeFileSync(paths.tarPath, buf);
  if (existsSync(paths.pendingMarker)) rmSync(paths.pendingMarker);
}

async function downloadUrl(url, pin) {
  const res = await fetch(url, { headers: authHeadersFor(url), redirect: "follow" });
  if (!res.ok) {
    throw new Error(`maps tarball download failed (${res.status}): ${url}`);
  }
  const buf = Buffer.from(await res.arrayBuffer());
  verifyAndWrite(buf, pin.sha256, pin.size);
}

async function cloneViaIsomorphicGit(pin) {
  const token = readToken();
  if (!token) {
    throw new Error("no git credentials for Origin (set ORIGIN_ACCESS_TOKEN)");
  }
  const [{ default: git }, { default: http }] = await Promise.all([
    import("isomorphic-git"),
    import("isomorphic-git/http/node"),
  ]);
  const fs = await import("node:fs");
  const scratch = join(paths.dataDir, "maps-tar-fetch");
  rmSync(scratch, { recursive: true, force: true });
  mkdirSync(scratch, { recursive: true });
  try {
    await git.clone({
      fs,
      http,
      dir: scratch,
      url: pin.git,
      ref: pin.ref,
      singleBranch: true,
      depth: 1,
      onAuth: () => ({ username: "x-access-token", password: token }),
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

async function fetchMapsTar(pin) {
  const { tarPath, legacyTarPath } = paths;
  if (existsSync(tarPath)) return;
  if (existsSync(legacyTarPath)) {
    mkdirSync(paths.dataDir, { recursive: true });
    copyFileSync(legacyTarPath, tarPath);
    return;
  }
  const errors = [];
  const token = readToken();
  const mapUrl = process.env.MAPS_TAR_URL?.trim();
  const pinUrl = pin.url.trim();

  const attempts = [];
  if (mapUrl && looksLikeArchiveUrl(mapUrl)) {
    attempts.push(() => downloadUrl(mapUrl, pin));
  } else if (mapUrl) {
    errors.push(`download: MAPS_TAR_URL is not a direct .tar.gz / .tgz link (skipped)`);
  }
  if (pinUrl && looksLikeArchiveUrl(pinUrl)) {
    attempts.push(() => downloadUrl(pinUrl, pin));
  }
  if (token) attempts.push(() => cloneViaIsomorphicGit(pin));

  for (const attempt of attempts) {
    try {
      await attempt();
      return;
    } catch (error) {
      errors.push(`${error instanceof Error ? error.message : String(error)}`);
    }
  }

  throw new Error(
    [
      "Could not fetch maps.tar.gz.",
      "Set MAPS_TAR_URL to a direct .tar.gz URL, or ORIGIN_ACCESS_TOKEN for the maps-assets tag.",
      ...errors.map((line) => `- ${line}`),
    ].join("\n"),
  );
}

export function mapsBuildMayStub() {
  if (process.env.MAPS_FETCH_REQUIRED === "1") return false;
  if (process.env.npm_lifecycle_event === "prebuild") return true;
  return (
    process.env.NEXT_PHASE === "phase-production-build" ||
    process.env.CI === "true" ||
    process.env.CI === "1"
  );
}

export function stubMapsForBuild() {
  const { publicMapsDir, mapsDir, pendingMarker, publicPlaceholder } = paths;
  mkdirSync(publicMapsDir, { recursive: true });
  mkdirSync(mapsDir, { recursive: true });
  writeFileSync(pendingMarker, "pending\n", "utf8");
  if (!existsSync(publicPlaceholder)) {
    writeFileSync(
      publicPlaceholder,
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1"/>',
      "utf8",
    );
  }
}

export async function ensureMapsTar() {
  try {
    await fetchMapsTar(parsePin(readFileSync(pinPath, "utf8")));
  } catch (error) {
    if (mapsBuildMayStub()) {
      stubMapsForBuild();
      return;
    }
    throw error;
  }
}

function assertMapsTarSafe(archivePath, execFileSync) {
  const listing = execFileSync("tar", ["-tzf", archivePath], { encoding: "utf8" });
  for (const line of listing.split("\n")) {
    const entry = line.trim();
    if (!entry) continue;
    if (entry.startsWith("/") || entry.includes("../") || entry.startsWith("..")) {
      throw new Error(`maps archive has unsafe path: ${entry}`);
    }
  }
}

async function extractTarArchive(archivePath, dest, execFileSync) {
  mkdirSync(dest, { recursive: true });
  try {
    const { execSync } = await import("node:child_process");
    execSync(`tar -xzf "${archivePath}" -C "${dest}"`, { stdio: "pipe" });
  } catch {
    const { extract } = await import("tar");
    await extract({ file: archivePath, cwd: dest });
  }
}

/** Unpack a tar already on disk. Never fetches. */
export async function unpackLocalMapsTar() {
  const { execFileSync } = await import("node:child_process");
  const { tarPath, legacyTarPath, mapsDir, pendingMarker, dataDir } = paths;
  if (!existsSync(tarPath) && existsSync(legacyTarPath)) {
    mkdirSync(dataDir, { recursive: true });
    copyFileSync(legacyTarPath, tarPath);
  }
  if (!existsSync(tarPath)) {
    console.warn("maps tar missing at runtime; not fetching");
    return;
  }
  const pin = parsePin(readFileSync(pinPath, "utf8"));
  const buf = readFileSync(tarPath);
  const sha = createHash("sha256").update(buf).digest("hex");
  if (pin.sha256 && sha !== pin.sha256) {
    throw new Error(`maps.tar.gz sha256 mismatch (got ${sha}, expected ${pin.sha256})`);
  }
  if (pin.size > 0 && buf.length !== pin.size) {
    throw new Error(`maps.tar.gz size mismatch (got ${buf.length}, expected ${pin.size})`);
  }
  assertMapsTarSafe(tarPath, execFileSync);
  await extractTarArchive(tarPath, mapsDir, execFileSync);
  if (existsSync(pendingMarker)) rmSync(pendingMarker);
}

export async function ensureMapsUnpacked() {
  await ensureMapsTar();
  await unpackLocalMapsTar();
}