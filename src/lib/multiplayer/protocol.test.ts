import assert from "node:assert/strict";
import { describe, it } from "node:test";
import { normalizeRoomCode, randomRoomCode, ROOM_CODE_ALPHABET } from "./protocol.ts";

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
