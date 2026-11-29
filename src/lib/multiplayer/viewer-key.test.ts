import assert from "node:assert/strict";
import { describe, it } from "node:test";
import { trustedClientIp } from "./viewer-key.ts";

describe("trusted client IP", () => {
  it("ignores a spoofed leftmost X-Forwarded-For hop", () => {
    const request = new Request("http://localhost/api/room", {
      headers: {
        "x-forwarded-for": "203.0.113.9, 10.0.0.2",
        "x-real-ip": "10.0.0.2",
      },
    });
    assert.equal(trustedClientIp(request), "10.0.0.2");
  });

  it("uses the rightmost forwarded hop when no real-ip header is set", () => {
    const request = new Request("http://localhost/api/room", {
      headers: { "x-forwarded-for": "198.51.100.7, 10.1.1.8" },
    });
    assert.equal(trustedClientIp(request), "10.1.1.8");
  });

  it("does not treat a comma-list x-real-ip as trusted", () => {
    const request = new Request("http://localhost/api/room", {
      headers: {
        "x-real-ip": "203.0.113.9, 10.0.0.2",
        "x-forwarded-for": "10.0.0.2",
      },
    });
    assert.equal(trustedClientIp(request), "10.0.0.2");
  });
});
