import { createHash } from "node:crypto";
import { getIdentity } from "../../../cursor/identity.ts";

function singleHop(value: string | null): string {
  const ip = value?.trim() ?? "";
  if (!ip || ip.includes(",")) return "";
  return ip;
}

/** Address the reverse proxy added, never a client-supplied X-Forwarded-For prefix. */
export function trustedClientIp(request: Request): string {
  const real = singleHop(request.headers.get("x-real-ip"));
  if (real) return real;
  const cloudflare = singleHop(request.headers.get("cf-connecting-ip"));
  if (cloudflare) return cloudflare;
  const forwarded = request.headers.get("x-forwarded-for");
  if (forwarded) {
    const hops = forwarded
      .split(",")
      .map((hop) => hop.trim())
      .filter(Boolean);
    const last = hops[hops.length - 1];
    if (last) return last;
  }
  return "";
}

function hashedIpKey(ip: string): string {
  return `ip:${createHash("sha256").update(ip).digest("hex").slice(0, 24)}`;
}

export async function resolveViewerKey(request: Request): Promise<string | Response> {
  const identity = await getIdentity(request);
  if (identity.verified) return `person:${identity.sub}`;

  const ip = trustedClientIp(request);
  if (ip) return hashedIpKey(ip);

  return Response.json({ error: "sign_in_required" }, { status: 401 });
}
