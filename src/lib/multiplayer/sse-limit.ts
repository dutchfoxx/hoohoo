const MAX_STREAMS_PER_INSTANCE = 64;

type GlobalSse = typeof globalThis & {
  __snugSseStreams?: number;
};

const glob = globalThis as GlobalSse;

export function tryAcquireEventStream(): boolean {
  const n = glob.__snugSseStreams ?? 0;
  if (n >= MAX_STREAMS_PER_INSTANCE) return false;
  glob.__snugSseStreams = n + 1;
  return true;
}

export function releaseEventStream(): void {
  const n = glob.__snugSseStreams ?? 0;
  glob.__snugSseStreams = Math.max(0, n - 1);
}