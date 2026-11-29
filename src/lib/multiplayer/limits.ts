export const MAX_ACTIVE_ROOMS_PER_VIEWER = 3;
export const MAX_PLAYERS_PER_ROOM = 20;
export const MAX_SSE_PER_VIEWER = 3;
export const MAX_SSE_GLOBAL = 64;
export const MAX_ROOM_CREATES_PER_MINUTE = 6;

type Bucket = { count: number; resetAt: number };

const createBuckets = new Map<string, Bucket>();

export function allowRoomCreate(viewerKey: string): boolean {
  const now = Date.now();
  const bucket = createBuckets.get(viewerKey);
  if (!bucket || now > bucket.resetAt) {
    createBuckets.set(viewerKey, { count: 1, resetAt: now + 60_000 });
    return true;
  }
  if (bucket.count >= MAX_ROOM_CREATES_PER_MINUTE) return false;
  bucket.count += 1;
  return true;
}