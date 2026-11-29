const MAX_AGE = 12 * 60 * 60;

export function hostCookieName(code: string): string {
  return `snug-host-${code}`;
}

export function playerCookieName(code: string): string {
  return `snug-player-${code}`;
}

export function readCookie(request: Request, name: string): string | null {
  const header = request.headers.get("cookie");
  if (!header) return null;
  for (const part of header.split(";")) {
    const cut = part.indexOf("=");
    if (cut < 0) continue;
    if (part.slice(0, cut).trim() !== name) continue;
    try {
      return decodeURIComponent(part.slice(cut + 1).trim());
    } catch {
      return part.slice(cut + 1).trim();
    }
  }
  return null;
}

function cookieHost(request: Request): string {
  const forwarded = request.headers.get("x-forwarded-host")?.split(",")[0]?.trim() ?? "";
  return (forwarded || new URL(request.url).hostname).split(":")[0]?.toLowerCase() ?? "";
}

function cookieIsSecure(request: Request): boolean {
  if (new URL(request.url).protocol === "https:") return true;
  const proto = request.headers.get("x-forwarded-proto")?.split(",")[0]?.trim().toLowerCase();
  if (proto === "https") return true;
  const host = cookieHost(request);
  return host !== "localhost" && host !== "127.0.0.1" && host !== "::1" && host !== "0.0.0.0";
}

export function serializeAuthCookie(request: Request, name: string, value: string): string {
  const secure = cookieIsSecure(request) ? "; Secure" : "";
  return `${name}=${encodeURIComponent(value)}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${MAX_AGE}${secure}`;
}
