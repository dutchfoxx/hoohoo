export const MAX_ROOM_BODY_BYTES = 64_000;

export function declaredBodyTooLarge(request: Request, maxBytes = MAX_ROOM_BODY_BYTES): boolean {
  const raw = request.headers.get("content-length");
  if (raw == null || raw === "") return false;
  const size = Number(raw);
  return Number.isFinite(size) && size > maxBytes;
}

export function tooLargeResponse(): Response {
  return Response.json({ error: "That request is too large." }, { status: 413 });
}

export async function readLimitedJson<T>(
  request: Request,
  maxBytes = MAX_ROOM_BODY_BYTES,
): Promise<T | Response> {
  if (declaredBodyTooLarge(request, maxBytes)) return tooLargeResponse();
  const reader = request.body?.getReader();
  if (!reader) {
    return Response.json({ error: "Unknown message." }, { status: 400 });
  }
  const chunks: Uint8Array[] = [];
  let size = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.byteLength;
    if (size > maxBytes) {
      await reader.cancel();
      return tooLargeResponse();
    }
    chunks.push(value);
  }
  const bytes = new Uint8Array(size);
  let offset = 0;
  for (const chunk of chunks) {
    bytes.set(chunk, offset);
    offset += chunk.byteLength;
  }
  try {
    return JSON.parse(new TextDecoder().decode(bytes)) as T;
  } catch {
    return Response.json({ error: "Unknown message." }, { status: 400 });
  }
}
