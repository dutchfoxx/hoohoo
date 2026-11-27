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

  it("spends each question shape once before repeating it", () => {
    const iso = questions.filter((question) => question.subtype === "geo-iso");
    const atomic = questions.filter((question) => question.subtype === "element-atomic");
    const symbol = questions.filter((question) => question.subtype === "element-symbol");
    assert.ok(iso.length > 20);
    assert.ok(atomic.length > 20);
    assert.ok(symbol.length > 20);

    const rounds = (settings: {
      categories: typeof CATEGORIES[number][];
      count: number;
      minDifficulty: number;
      maxDifficulty: number;
    }) => {
      const repeats: string[] = [];
      for (let seed = 1; seed <= 40; seed++) {
        const round = dealRound(questions, settings, rng(seed));
        assert.equal(round.length, settings.count);
        const seen = new Map<string, number>();
        for (const question of round) {
          if (!question.subtype) continue;
          seen.set(question.subtype, (seen.get(question.subtype) ?? 0) + 1);
        }
        for (const [subtype, count] of seen) {
          if (count > 1) repeats.push(`${subtype} x${count}`);
        }
      }
      return repeats;
    };

    const pub = {
      categories: [...CATEGORIES],
      count: 10,
      minDifficulty: 2,
      maxDifficulty: 6,
    };
    assert.deepEqual(rounds(pub), []);
    assert.deepEqual(
      rounds({ categories: ["Geography"], count: 10, minDifficulty: 1, maxDifficulty: 10 }),
      [],
    );
    assert.deepEqual(
      rounds({ categories: ["Science"], count: 10, minDifficulty: 2, maxDifficulty: 6 }),
      [],
    );
    assert.deepEqual(
      rounds({ categories: [...CATEGORIES], count: 10, minDifficulty: 1, maxDifficulty: 10 }),
      [],
    );

    const mixed = { categories: ["General Knowledge" as const], count: 10, minDifficulty: 1, maxDifficulty: 10 };
    const goldSymbol = card("gold-symbol", "element-symbol");
    goldSymbol.family = "element:Au";
    const goldAtomic = card("gold-atomic", "element-atomic");
    goldAtomic.family = "element:Au";
    const spread = dealRound(
      [goldSymbol, goldAtomic, ...Array.from({ length: 5 }, (_, index) => card(`fresh-${index}`, `shape-${index}`))],
      { ...mixed, count: 3 },
      () => 0.1,
    );
    assert.equal(spread.filter((question) => question.family === "element:Au").length, 1);

    const onlyIso = dealRound(
      [
        ...Array.from({ length: 8 }, (_, index) => card(`iso-${index}`, "geo-iso")),
        ...Array.from({ length: 8 }, (_, index) => card(`other-${index}`)),
      ],
      mixed,
      () => 0.2,
    );
    assert.equal(onlyIso.filter((question) => question.subtype === "geo-iso").length, 2);

    const thin = dealRound(
      Array.from({ length: 6 }, (_, index) => card(`only-${index}`, "element-atomic")),
      { ...mixed, count: 6 },
      () => 0.4,
    );
    assert.equal(thin.length, 6);
  });
});

function card(id: string, subtype?: string): Question {
  return {
    id,
    category: "General Knowledge",
    difficulty: 4,
    prompt: `${id}?`,
    answers: ["x"],
    kind: "text",
    subtype,
  };
}

function rng(seed: number): () => number {
  let state = seed >>> 0;
  return () => {
    state = (Math.imul(1664525, state) + 1013904223) >>> 0;
    return state / 4294967296;
  };
}
