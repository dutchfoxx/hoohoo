import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";
import {
  answerFields,
  decodeDualLock,
  encodeDualLock,
  gradeDoubleAnswer,
  isDoubleAnswer,
  revealAnswer,
} from "./answers.ts";
import { fieldStakePoints } from "./scoring.ts";
import type { Question } from "./types.ts";

const questions = JSON.parse(
  readFileSync(new URL("../data/questions.json", import.meta.url), "utf8"),
) as Question[];

const starry = questions.find((question) => question.answers[0] === "The Starry Night");

describe("double answers", () => {
  it("splits typed and choice stakes in half", () => {
    assert.equal(fieldStakePoints(3, "type", 2), 25);
    assert.equal(fieldStakePoints(3, "choice", 2), 10);
    assert.equal(fieldStakePoints(1, "type", 2), 10);
    assert.equal(fieldStakePoints(5, "type", 1), 100);
  });

  it("pays both fields when the title and artist are typed", () => {
    assert.ok(starry);
    assert.equal(isDoubleAnswer(starry), true);
    const fields = answerFields(starry);
    assert.equal(fields.length, 2);
    assert.equal(fields[0]?.label, "Art piece name");
    assert.equal(fields[1]?.label, "Artist");
    const graded = gradeDoubleAnswer(starry, [
      { key: "title", input: "Starry Night", mode: "type" },
      { key: "artist", input: "Van Gogh", mode: "type" },
    ]);
    assert.equal(graded.status, "correct");
    assert.equal(graded.delta, 20);
    assert.equal(graded.typedDelta, 20);
    assert.equal(revealAnswer(starry), "The Starry Night · Vincent van Gogh");
  });

  it("lets you type one field and pick the other", () => {
    assert.ok(starry);
    const artist = answerFields(starry)[1];
    assert.ok(artist);
    const graded = gradeDoubleAnswer(starry, [
      { key: "title", input: "The Starry Night", mode: "type" },
      { key: "artist", input: artist.choices[0] ?? "Vincent van Gogh", mode: "choice" },
    ]);
    assert.equal(graded.status, "correct");
    assert.equal(graded.delta, 15);
    assert.equal(graded.typedDelta, 10);
  });

  it("scores a miss on one field without wiping the other", () => {
    assert.ok(starry);
    const graded = gradeDoubleAnswer(starry, [
      { key: "title", input: "The Starry Night", mode: "type" },
      { key: "artist", input: "Picasso", mode: "choice" },
    ]);
    assert.equal(graded.status, "close");
    assert.equal(graded.delta, 8);
  });

  it("round-trips a dual lock payload", () => {
    const encoded = encodeDualLock([
      { key: "title", input: "Mona Lisa", mode: "type" },
      { key: "artist", input: "Leonardo da Vinci", mode: "choice" },
    ]);
    assert.ok(encoded.length < 800);
    assert.deepEqual(decodeDualLock(encoded), [
      { key: "title", input: "Mona Lisa", mode: "type" },
      { key: "artist", input: "Leonardo da Vinci", mode: "choice" },
    ]);
  });
});
