import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";
import { buildFourChoices, isChoiceCorrect } from "./choices.ts";
import type { Question } from "./types.ts";

const QUESTIONS = JSON.parse(
  readFileSync(new URL("../data/questions.json", import.meta.url), "utf8"),
) as Question[];

describe("buildFourChoices", () => {
  it("returns four unique options with the correct answer included", () => {
    const question = QUESTIONS[0];
    assert.ok(question);
    const options = buildFourChoices(question, QUESTIONS, () => 0.42);
    assert.equal(options.length, 4);
    assert.ok(options.includes(question.answers[0] ?? ""));
    const keys = new Set(options.map((option) => option.toLowerCase()));
    assert.equal(keys.size, 4);
  });

  it("never uses another accepted answer as a distractor", () => {
    const multi = QUESTIONS.find((q) => q.answers.length > 1);
    assert.ok(multi);
    const options = buildFourChoices(multi, QUESTIONS, () => 0.1);
    for (const alt of multi.answers.slice(1)) {
      assert.ok(!options.includes(alt) || alt === multi.answers[0]);
    }
  });

  it("grades choice against any accepted answer", () => {
    const multi = QUESTIONS.find((q) => q.answers.length > 1);
    assert.ok(multi);
    const alt = multi.answers[1];
    assert.ok(alt);
    assert.equal(isChoiceCorrect(alt, multi), true);
  });
});