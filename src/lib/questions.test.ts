import assert from "node:assert/strict";
import { describe, it } from "node:test";
import { readFileSync } from "node:fs";
import { matchAnswer } from "./match.ts";
import { dealRound, poolFor } from "./quiz.ts";
import { CATEGORIES, type Question } from "./types.ts";

const questions = JSON.parse(
  readFileSync(new URL("../data/questions.json", import.meta.url), "utf8"),
) as Question[];

describe("question bank", () => {
  it("has 5000 ranked questions across the categories", () => {
    assert.ok(questions.length >= 5000);
    const ids = new Set(questions.map((question) => question.id));
    assert.equal(ids.size, questions.length);
    const prompts = new Set(questions.map((question) => question.prompt.toLowerCase()));
    assert.equal(prompts.size, questions.length);
    for (const question of questions) {
      assert.ok(CATEGORIES.includes(question.category), question.category);
      assert.ok(question.difficulty >= 1 && question.difficulty <= 10);
      assert.ok(question.answers.length > 0);
      assert.ok(question.prompt.endsWith("?"));
    }
    for (const level of [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) {
      assert.ok(questions.some((question) => question.difficulty === level), `missing difficulty ${level}`);
    }
    for (const category of CATEGORIES) {
      assert.ok(questions.some((question) => question.category === category), category);
    }
  });

  it("keeps a pub round general and puts niche questions higher", () => {
    const difficulty = new Map(questions.map((question) => [question.prompt, question.difficulty]));
    const atLeast = (prompt: string, level: number) => {
      assert.ok((difficulty.get(prompt) ?? 0) >= level, `${prompt} is ${difficulty.get(prompt)}`);
    };
    const atMost = (prompt: string, level: number) => {
      assert.ok((difficulty.get(prompt) ?? 99) <= level, `${prompt} is ${difficulty.get(prompt)}`);
    };
    atLeast("Who recorded Drain You?", 7);
    atLeast("Who wrote The Ambassadors?", 7);
    atLeast("Who wrote Demons?", 7);
    atLeast("In which year did Britain abolish slavery in most of the empire?", 7);
    atLeast("What is the postal abbreviation for the US state of Oklahoma?", 7);
    atLeast("What is the currency of Afghanistan?", 7);
    atMost("What do you call a person from the Netherlands?", 3);
    atMost("Who recorded Bohemian Rhapsody?", 2);
    atMost("What is the capital of France?", 2);
    const pub = questions.filter((question) => question.difficulty >= 2 && question.difficulty <= 6);
    assert.ok(pub.length >= 1500);
  });

  it("accepts every canonical answer and stored alternative", () => {
    const failures: string[] = [];
    for (const question of questions) {
      for (const answer of question.answers) {
        const result = matchAnswer(answer, question);
        if (result.status !== "correct") {
          failures.push(`${question.prompt} :: ${answer} -> ${result.status}`);
        }
      }
    }
    assert.deepEqual(failures, []);
  });

  it("deals a round inside the chosen band", () => {
    const settings = {
      categories: [...CATEGORIES],
      count: 10,
      minDifficulty: 3,
      maxDifficulty: 6,
    };
    const round = dealRound(questions, settings, () => 0.3);
    assert.equal(round.length, 10);
    for (const question of round) {
      assert.ok(question.difficulty >= 3 && question.difficulty <= 6);
    }
    assert.ok(poolFor(questions, { ...settings, categories: ["Geography"] }).length > 100);
  });
});
