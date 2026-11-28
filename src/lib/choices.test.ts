import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { describe, it } from "node:test";
import { buildFourChoices, isChoiceCorrect } from "./choices.ts";
import type { Question } from "./types.ts";

const QUESTIONS = JSON.parse(
  readFileSync(new URL("../data/questions.json", import.meta.url), "utf8"),
) as Question[];

function seed(n: number): () => number {
  let value = n;
  return () => {
    value = (value * 16807) % 2147483647;
    return (value - 1) / 2147483646;
  };
}

function fold(input: string): string {
  return input.toLowerCase().replace(/\s+/g, " ").trim();
}

describe("buildFourChoices", () => {
  it("returns four unique authored options including the canonical answer", () => {
    const question = QUESTIONS[0];
    assert.ok(question);
    const options = buildFourChoices(question, QUESTIONS, seed(42));
    assert.equal(options.length, 4);
    assert.ok(options.includes(question.answers[0] ?? ""));
    assert.equal(new Set(options.map(fold)).size, 4);
  });

  it("never uses another accepted answer as a distractor", () => {
    for (const question of QUESTIONS) {
      const accepted = new Set(question.answers.map(fold));
      for (const option of question.choices.slice(1)) {
        assert.ok(!accepted.has(fold(option)), `${question.prompt} foil ${option}`);
      }
    }
  });

  it("grades choice against any accepted answer", () => {
    const multi = QUESTIONS.find((q) => q.answers.length > 1);
    assert.ok(multi);
    const alt = multi.answers[1];
    assert.ok(alt);
    assert.equal(isChoiceCorrect(alt, multi), true);
  });

  it("keeps NATO W among other W-words, not other letters' code words", () => {
    const nato = QUESTIONS.find((q) => /phonetic alphabet/i.test(q.prompt));
    assert.ok(nato);
    const options = buildFourChoices(nato, QUESTIONS, seed(7));
    assert.ok(options.includes("Whiskey"));
    for (const option of options) {
      assert.equal(option[0]?.toUpperCase(), "W", `${option} does not start with W`);
    }
    assert.ok(!options.includes("Victor"));
    assert.ok(!options.includes("Yankee"));
  });

  it("matches letter-count and two-word constraints on every option", () => {
    for (const question of QUESTIONS) {
      const six = question.prompt.match(/\bsix-letter\b/i);
      const four = question.prompt.match(/\bfour-letter\b/i);
      const three = question.prompt.match(/\bthree-letter\b/i);
      const two = question.prompt.match(/\btwo-word\b/i);
      const needed = six ? 6 : four ? 4 : three ? 3 : null;
      for (const option of question.choices) {
        if (needed) {
          const letters = option.replace(/[^A-Za-z]/g, "");
          assert.equal(letters.length, needed, `${question.prompt} :: ${option}`);
        }
        if (two) {
          assert.equal(option.trim().split(/\s+/).length, 2, `${question.prompt} :: ${option}`);
        }
      }
    }
  });

  it("gives every question four authored same-kind options", () => {
    for (const question of QUESTIONS) {
      assert.equal(question.choices.length, 4, question.prompt);
      assert.equal(fold(question.choices[0] ?? ""), fold(question.answers[0] ?? ""));
      const options = buildFourChoices(question, QUESTIONS, seed(question.prompt.length + 13));
      assert.equal(options.length, 4, question.prompt);
      assert.ok(options.includes(question.answers[0] ?? ""), question.prompt);
    }
  });
});
