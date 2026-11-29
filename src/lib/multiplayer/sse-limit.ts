import { MAX_SSE_GLOBAL, MAX_SSE_PER_ROOM, MAX_SSE_PER_VIEWER } from "./limits.ts";

type GlobalSse = typeof globalThis & {
  __snugSseGlobal?: number;
  __snugSseByViewer?: Map<string, number>;
  __snugSseByRoom?: Map<string, number>;
};

const glob = globalThis as GlobalSse;

function byViewer(): Map<string, number> {
  glob.__snugSseByViewer ??= new Map();
  return glob.__snugSseByViewer;
}

function byRoom(): Map<string, number> {
  glob.__snugSseByRoom ??= new Map();
  return glob.__snugSseByRoom;
}

export function tryAcquireEventStream(viewerKey: string, roomCode: string): boolean {
  const global = glob.__snugSseGlobal ?? 0;
  const viewers = byViewer();
  const rooms = byRoom();
  const perViewer = viewers.get(viewerKey) ?? 0;
  const perRoom = rooms.get(roomCode) ?? 0;
  if (global >= MAX_SSE_GLOBAL || perViewer >= MAX_SSE_PER_VIEWER || perRoom >= MAX_SSE_PER_ROOM) {
    return false;
  }
  glob.__snugSseGlobal = global + 1;
  viewers.set(viewerKey, perViewer + 1);
  rooms.set(roomCode, perRoom + 1);
  return true;
}

export function releaseEventStream(viewerKey: string, roomCode: string): void {
  const global = glob.__snugSseGlobal ?? 0;
  glob.__snugSseGlobal = Math.max(0, global - 1);
  const viewers = byViewer();
  const rooms = byRoom();
  const perViewer = viewers.get(viewerKey) ?? 0;
  if (perViewer <= 1) viewers.delete(viewerKey);
  else viewers.set(viewerKey, perViewer - 1);
  const perRoom = rooms.get(roomCode) ?? 0;
  if (perRoom <= 1) rooms.delete(roomCode);
  else rooms.set(roomCode, perRoom - 1);
}
