export const HOST_SECRET_HEADER = "x-snug-host-secret";

export function readHostSecret(request: Request): string | null {
  const header = request.headers.get(HOST_SECRET_HEADER)?.trim();
  if (header) return header;
  return null;
}