import { requireIdentity } from "../../../cursor/identity.ts";

export async function requireSignedIn(request: Request) {
  const identity = await requireIdentity(request);
  if (identity instanceof Response) return identity;
  return identity;
}