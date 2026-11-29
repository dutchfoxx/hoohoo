import assert from "node:assert/strict";
import { describe, it } from "node:test";
import { randomUUID } from "node:crypto";
import { allowJoin, MAX_JOINS_PER_MINUTE } from "./limits.ts";
import { declaredBodyTooLarge, MAX_ROOM_BODY_BYTES, readLimitedJson } from "./read-body.ts";
import { secretsMatch } from "./secrets.ts";

describe("secretsMatch", () => {
  it("accepts the expected invite and rejects empty or wrong values", () => {
    const key = randomUUID();
    assert.equal(secretsMatch(key, key), true);
    assert.equal(secretsMatch("", key), false);
    assert.equal(secretsMatch(key, ""), false);
    assert.equal(secretsMatch("nope", key), false);
    assert.equal(secretsMatch(undefined, key), false);
  });
});

describe("room body limits", () => {
  it("rejects a declared oversize content-length", () => {
    const request = new Request("http://localhost/api/room/ABCD", {
      method: "POST",
      headers: { "content-length": String(MAX_ROOM_BODY_BYTES + 1) },
    });
    assert.equal(declaredBodyTooLarge(request), true);
  });

  it("caps the body before parsing JSON", async () => {
    const request = new Request("http://localhost/api/room/ABCD", {
      method: "POST",
      body: "x".repeat(MAX_ROOM_BODY_BYTES + 8),
    });
    const result = await readLimitedJson(request);
    assert.ok(result instanceof Response);
    assert.equal(result.status, 413);
  });

  it("parses a small JSON body", async () => {
    const request = new Request("http://localhost/api/room/ABCD", {
      method: "POST",
      body: JSON.stringify({ type: "JOIN", playerName: "Ada", joinKey: "k" }),
    });
    const result = await readLimitedJson<{ type: string; playerName: string }>(request);
    assert.ok(!(result instanceof Response));
    assert.equal(result.type, "JOIN");
    assert.equal(result.playerName, "Ada");
  });
});

describe("join rate limit", () => {
  it("stops extra joins from the same viewer in a minute", () => {
    const viewer = `test:${randomUUID()}`;
    for (let index = 0; index < MAX_JOINS_PER_MINUTE; index++) {
      assert.equal(allowJoin(viewer), true);
    }
    assert.equal(allowJoin(viewer), false);
  });
});
