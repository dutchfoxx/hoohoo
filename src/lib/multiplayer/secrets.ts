import { timingSafeEqual } from "node:crypto";

export function secretsMatch(given: unknown, expected: string): boolean {
  if (typeof given !== "string" || !expected) return false;
  const left = Buffer.from(given);
  const right = Buffer.from(expected);
  if (left.length === 0 || left.length !== right.length) return false;
  return timingSafeEqual(left, right);
}
