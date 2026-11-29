export const MAX_ACTIVE_ROOMS_PER_VIEWER = 3;
export const MAX_PLAYERS_PER_ROOM = 20;
export const MAX_SSE_PER_VIEWER = 3;
export const MAX_SSE_PER_ROOM = 24;
export const MAX_SSE_GLOBAL = 48;
export const MAX_SSE_MS = 8 * 60 * 1000;
export const MAX_ROOM_CREATES_PER_MINUTE = 6;
export const MAX_ROOM_PROBES_PER_MINUTE = 20;
export const MAX_JOINS_PER_MINUTE = 8;
export const MAX_ROOM_POSTS_PER_MINUTE = 40;

type Bucket = { count: number; resetAt: number };

const createBuckets = new Map<string, Bucket>();
const probeBuckets = new Map<string, Bucket>();
const joinBuckets = new Map<string, Bucket>();
const postBuckets = new Map<string, Bucket>();

function take(buckets: Map<string, Bucket>, key: string, max: number): boolean {
  const now = Date.now();
  const bucket = buckets.get(key);
  if (!bucket || now > bucket.resetAt) {
    buckets.set(key, { count: 1, resetAt: now + 60_000 });
    return true;
  }
  if (bucket.count >= max) return false;
  bucket.count += 1;
  return true;
}

export function allowRoomCreate(viewerKey: string): boolean {
  return take(createBuckets, viewerKey, MAX_ROOM_CREATES_PER_MINUTE);
}

export function allowRoomProbe(viewerKey: string): boolean {
  return take(probeBuckets, viewerKey, MAX_ROOM_PROBES_PER_MINUTE);
}

export function allowJoin(viewerKey: string): boolean {
  return take(joinBuckets, viewerKey, MAX_JOINS_PER_MINUTE);
}

export function allowRoomPost(viewerKey: string): boolean {
  return take(postBuckets, viewerKey, MAX_ROOM_POSTS_PER_MINUTE);
}
