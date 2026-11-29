import { getIdentity } from "../../../cursor/identity.ts";

export async function resolveViewerKey(request: Request): Promise<string | Response> {
  const identity = await getIdentity(request);
  if (identity.verified) return `person:${identity.sub}`;

  const forwarded = request.headers.get("x-forwarded-for");
  const ip =
    forwarded?.split(",")[0]?.trim() ||
    request.headers.get("x-real-ip")?.trim() ||
    request.headers.get("cf-connecting-ip")?.trim() ||
    "";
  if (ip) return `ip:${ip}`;

  return Response.json({ error: "sign_in_required" }, { status: 401 });
}