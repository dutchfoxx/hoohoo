import { MAX_SSE_GLOBAL, MAX_SSE_PER_VIEWER } from "./limits.ts";

type GlobalSse = typeof globalThis & {
  __snugSseGlobal?: number;
  __snugSseByViewer?: Map<string, number>;
};

const glob = globalThis as GlobalSse;

function map(): Map<string, number> {
  glob.__snugSseByViewer ??= new Map();
  return glob.__snugSseByViewer;
}

export function tryAcquireEventStream(viewerKey: string): boolean {
  const global = glob.__snugSseGlobal ?? 0;
  const byViewer = map();
  const perViewer = byViewer.get(viewerKey) ?? 0;
  if (global >= MAX_SSE_GLOBAL || perViewer >= MAX_SSE_PER_VIEWER) return false;
  glob.__snugSseGlobal = global + 1;
  byViewer.set(viewerKey, perViewer + 1);
  return true;
}

export function releaseEventStream(viewerKey: string): void {
  const global = glob.__snugSseGlobal ?? 0;
  glob.__snugSseGlobal = Math.max(0, global - 1);
  const byViewer = map();
  const perViewer = byViewer.get(viewerKey) ?? 0;
  if (perViewer <= 1) byViewer.delete(viewerKey);
  else byViewer.set(viewerKey, perViewer - 1);
}