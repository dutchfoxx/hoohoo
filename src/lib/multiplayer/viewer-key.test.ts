import assert from "node:assert/strict";
import { describe, it } from "node:test";
import { trustedClientIp } from "./viewer-key.ts";

describe("trusted client IP", () => {
  it("uses the rightmost forwarded hop and ignores a spoofed prefix", () => {
    const request = new Request("http://localhost/api/room", {
      headers: {
        "x-forwarded-for": "203.0.113.9, 10.0.0.2",
        "x-real-ip": "198.51.100.7",
      },
    });
    assert.equal(trustedClientIp(request), "10.0.0.2");
  });

  it("does not trust x-real-ip or cf-connecting-ip without x-forwarded-for", () => {
    const real = new Request("http://localhost/api/room", {
      headers: { "x-real-ip": "203.0.113.9" },
    });
    const cloudflare = new Request("http://localhost/api/room", {
      headers: { "cf-connecting-ip": "203.0.113.9" },
    });
    assert.equal(trustedClientIp(real), "");
    assert.equal(trustedClientIp(cloudflare), "");
  });
});
