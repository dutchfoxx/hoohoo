export const HOST_SECRET_HEADER = "x-snug-host-secret";

export function readHostSecret(request: Request): string | null {
  const header = request.headers.get(HOST_SECRET_HEADER)?.trim();
  if (header) return header;
  try {
    const secret = new URL(request.url).searchParams.get("secret")?.trim();
    if (secret) return secret;
  } catch {
    /* ignore malformed URLs */
  }
  return null;
}