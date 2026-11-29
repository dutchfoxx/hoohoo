import assert from "node:assert/strict";
import { describe, it } from "node:test";
import {
  FACE_DATA_PREFIX,
  FACE_MAX_CHARS,
  normalizeRoomCode,
  randomRoomCode,
  redactTableIdentities,
  ROOM_CODE_ALPHABET,
  sanitizeFace,
  sanitizeMediaSrc,
  type TableSync,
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

describe("quiz media URLs", () => {
  it("keeps same-origin image and audio paths", () => {
    assert.equal(sanitizeMediaSrc("/images/people/charlie-chaplin.webp", "image"), "/images/people/charlie-chaplin.webp");
    assert.equal(sanitizeMediaSrc("/images/people/pelé.webp", "image"), "/images/people/pelé.webp");
    assert.equal(sanitizeMediaSrc("/maps/pincap-fr.svg", "image"), "/maps/pincap-fr.svg");
    assert.equal(sanitizeMediaSrc("/audio/clip.mp3", "audio"), "/audio/clip.mp3");
  });

  it("drops remote, data, and traversal URLs", () => {
    assert.equal(sanitizeMediaSrc("https://evil.example/x.webp", "image"), undefined);
    assert.equal(sanitizeMediaSrc("javascript:alert(1)", "image"), undefined);
    assert.equal(sanitizeMediaSrc("/images/../maps/x.svg", "image"), undefined);
    assert.equal(sanitizeMediaSrc("/audio/clip.mp3", "image"), undefined);
    assert.equal(sanitizeMediaSrc("/images/face.webp", "audio"), undefined);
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

describe("table identity redaction", () => {
  it("strips names, faces, and typed answers from a public sync", () => {
    const face = `${FACE_DATA_PREFIX}${"A".repeat(40)}==`;
    const message: TableSync = {
      type: "STATE_SYNC",
      phase: "reveal",
      hostPlays: false,
      roundIndex: 1,
      roundTotal: 10,
      players: [{ name: "Ada", locked: true, score: 12, rank: 1, face }],
      standings: [{ id: "p1", name: "Ada", score: 12, rank: 1, streak: 1, typedPoints: 12 }],
      reveal: {
        answer: "Paris",
        results: [
          {
            id: "p1",
            name: "Ada",
            input: "Paris",
            status: "correct",
            mode: "type",
            delta: 4,
            score: 12,
            rank: 1,
          },
        ],
      },
    };
    const redacted = redactTableIdentities(message);
    assert.equal(redacted.players[0]?.name, "Player");
    assert.equal(redacted.players[0]?.face, undefined);
    assert.equal(redacted.standings?.[0]?.name, "Player");
    assert.equal(redacted.reveal?.results[0]?.name, "Player");
    assert.equal(redacted.reveal?.results[0]?.input, "");
    assert.equal(redacted.reveal?.answer, "Paris");
  });
});
