import assert from "node:assert/strict";
import { describe, it } from "node:test";
import { hostCookieName, playerCookieName, readCookie, serializeAuthCookie } from "./table-cookies.ts";

describe("table cookies", () => {
  it("names cookies per table code", () => {
    assert.equal(hostCookieName("HOPP"), "snug-host-HOPP");
    assert.equal(playerCookieName("HOPP"), "snug-player-HOPP");
  });

  it("reads a named cookie from the request", () => {
    const request = new Request("http://localhost/api/room/HOPP/events", {
      headers: { cookie: "snug-player-HOPP=abc%2B123; other=nope" },
    });
    assert.equal(readCookie(request, "snug-player-HOPP"), "abc+123");
    assert.equal(readCookie(request, "missing"), null);
  });

  it("serialises an httpOnly table cookie", () => {
    const request = new Request("https://hoohoo.example/api/room");
    const cookie = serializeAuthCookie(request, "snug-host-HOPP", "secret+1");
    assert.match(cookie, /snug-host-HOPP=secret%2B1/);
    assert.match(cookie, /HttpOnly/);
    assert.match(cookie, /Secure/);
  });

  it("sets Secure when TLS ended at the proxy", () => {
    const request = new Request("http://127.0.0.1/api/room", {
      headers: {
        "x-forwarded-proto": "https",
        "x-forwarded-host": "hoohoo.apps.grok.bot",
      },
    });
    assert.match(serializeAuthCookie(request, "snug-host-HOPP", "x"), /Secure/);
  });

  it("keeps Secure off on local http", () => {
    const request = new Request("http://localhost:4721/api/room");
    assert.doesNotMatch(serializeAuthCookie(request, "snug-host-HOPP", "x"), /Secure/);
  });
});
