import assert from "node:assert/strict";
import { describe, it } from "node:test";
import {
  FACE_DATA_PREFIX,
  FACE_MAX_CHARS,
  normalizeRoomCode,
  randomRoomCode,
  ROOM_CODE_ALPHABET,
  sanitizeFace,
} from "./protocol.ts";

describe("room codes", () => {
  it("mints four letters from the alphabet", () => {
    for (let index = 0; index < 20; index++) {
      const code = randomRoomCode();
      assert.equal(code.length, 4);
      assert.ok([...code].every((letter) => ROOM_CODE_ALPHABET.includes(letter)));
    }
  });

  it("normalises typed codes and rejects junk", () => {
    assert.equal(normalizeRoomCode("ab-12cd"), "ABCD");
    assert.equal(normalizeRoomCode(" hopp "), "HOPP");
    assert.equal(normalizeRoomCode("AB"), null);
    assert.equal(normalizeRoomCode(""), null);
  });
});

describe("player faces", () => {
  it("keeps a short jpeg data url", () => {
    const face = `${FACE_DATA_PREFIX}${"A".repeat(40)}==`;
    assert.equal(sanitizeFace(face), face);
  });

  it("rejects junk and oversize payloads", () => {
    assert.equal(sanitizeFace("https://evil.example/face.jpg"), null);
    assert.equal(sanitizeFace(`${FACE_DATA_PREFIX}not valid`), null);
    assert.equal(sanitizeFace(`${FACE_DATA_PREFIX}${"A".repeat(FACE_MAX_CHARS)}`), null);
  });
});
