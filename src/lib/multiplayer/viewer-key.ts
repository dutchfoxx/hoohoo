import { createHash } from "node:crypto";
import { getIdentity } from "../../../cursor/identity.ts";

/** Last hop the reverse proxy appended. Ignore client-supplied x-real-ip / CF headers. */
export function trustedClientIp(request: Request): string {
  const forwarded = request.headers.get("x-forwarded-for");
  if (!forwarded) return "";
  const hops = forwarded
    .split(",")
    .map((hop) => hop.trim())
    .filter(Boolean);
  return hops[hops.length - 1] ?? "";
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
