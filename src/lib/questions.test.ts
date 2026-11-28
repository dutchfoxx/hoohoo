import assert from "node:assert/strict";
import { describe, it } from "node:test";
import { existsSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
import { matchAnswer } from "./match.ts";
import { dealRound, poolFor } from "./quiz.ts";
import { CATEGORIES, type Question } from "./types.ts";

const questions = JSON.parse(
  readFileSync(new URL("../data/questions.json", import.meta.url), "utf8"),
) as Question[];
const publicRoot = join(dirname(fileURLToPath(import.meta.url)), "../../public");

describe("question bank", () => {
  it("has exactly 534 well-balanced, ranked questions across all categories", () => {
    assert.equal(questions.length, 534);
    const ids = new Set(questions.map((question) => question.id));
    assert.equal(ids.size, questions.length);
    const prompts = new Set(questions.map((question) => question.prompt.toLowerCase()));
    assert.equal(prompts.size, questions.length);

    for (const question of questions) {
      assert.ok(CATEGORIES.includes(question.category), question.category);
      assert.ok(question.difficulty >= 1 && question.difficulty <= 10);
      assert.ok(question.answers.length > 0);
      assert.equal(question.choices.length, 4, `missing choices: ${question.prompt}`);
      assert.equal(question.choices[0], question.answers[0], question.prompt);
      assert.ok(question.prompt.endsWith("?"), question.prompt);
      assert.ok(question.note && question.note.trim().length > 0, `missing note: ${question.prompt}`);
      if (question.category === "Maps") {
        assert.ok(question.image, `Maps card missing image: ${question.prompt}`);
        assert.ok(
          existsSync(join(publicRoot, question.image.replace(/^\//, ""))),
          `missing file for ${question.image}`,
        );
      }
    }

    for (const category of CATEGORIES) {
      const inCategory = questions.filter((question) => question.category === category);
      assert.ok(
        inCategory.length >= 33 && inCategory.length <= 34,
        `${category} has ${inCategory.length} questions`,
      );
      for (const level of [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) {
        const atLevel = inCategory.filter((question) => question.difficulty === level);
        assert.ok(
          atLevel.length >= 2,
          `${category} has only ${atLevel.length} questions at difficulty ${level}`,
        );
      }
    }
  });

  it("calibrates easy warm-ups low and specialist wipeouts high across presets", () => {
    const byFamily = new Map(questions.map((question) => [question.family, question.difficulty]));
    const atMost = (family: string, level: number) => {
      assert.ok((byFamily.get(family) ?? 99) <= level, `${family} is ${byFamily.get(family)}`);
    };
    const atLeast = (family: string, level: number) => {
      assert.ok((byFamily.get(family) ?? 0) >= level, `${family} is ${byFamily.get(family)}`);
    };

    atMost("geo:italy", 2);
    atMost("sci:mars", 2);
    atMost("lit:sherlock", 2);
    atMost("mus:queen", 2);
    atMost("food:guacamole", 2);
    atMost("maps:italy-outline", 2);

    atLeast("geo:bir-tawil", 9);
    atLeast("lang:hapax", 9);
    atLeast("math:banach-tarski", 9);
    atLeast("myth:ratatoskr", 9);
    atLeast("gk:zarf", 9);
    atLeast("maps:bhutan-outline", 9);
    atLeast("maps:lesotho-highlight", 9);

    const gentle = questions.filter((q) => q.difficulty >= 1 && q.difficulty <= 3);
    const pub = questions.filter((q) => q.difficulty >= 2 && q.difficulty <= 6);
    const keen = questions.filter((q) => q.difficulty >= 5 && q.difficulty <= 8);
    const fiendish = questions.filter((q) => q.difficulty >= 8 && q.difficulty <= 10);
    assert.ok(gentle.length >= 150, `gentle pool too small: ${gentle.length}`);
    assert.ok(pub.length >= 290, `pub pool too small: ${pub.length}`);
    assert.ok(keen.length >= 200, `keen pool too small: ${keen.length}`);
    assert.ok(fiendish.length >= 100, `fiendish pool too small: ${fiendish.length}`);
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

  it("deals a round inside the chosen band and spreads across categories", () => {
    const settings = {
      categories: [...CATEGORIES],
      count: 10,
      minDifficulty: 2,
      maxDifficulty: 6,
    };
    for (let seed = 1; seed <= 30; seed++) {
      const round = dealRound(questions, settings, rng(seed));
      assert.equal(round.length, 10);
      const uniqueCategories = new Set(round.map((q) => q.category));
      assert.equal(uniqueCategories.size, 10, `expected 10 distinct categories, got ${uniqueCategories.size}`);
      for (const question of round) {
        assert.ok(question.difficulty >= 2 && question.difficulty <= 6);
      }
    }
    assert.ok(poolFor(questions, { ...settings, categories: ["Geography"] }).length >= 20);
  });

  it("spends each question shape and fact once before repeating it", () => {
    const rounds = (settings: {
      categories: (typeof CATEGORIES)[number][];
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

    assert.deepEqual(
      rounds({ categories: [...CATEGORIES], count: 10, minDifficulty: 2, maxDifficulty: 6 }),
      [],
    );
    assert.deepEqual(
      rounds({ categories: [...CATEGORIES], count: 10, minDifficulty: 1, maxDifficulty: 10 }),
      [],
    );

    const mixed = {
      categories: ["General Knowledge" as const],
      count: 10,
      minDifficulty: 1,
      maxDifficulty: 10,
    };
    const goldSymbol = card("gold-symbol", "element-symbol");
    goldSymbol.family = "element:Au";
    const goldAtomic = card("gold-atomic", "element-atomic");
    goldAtomic.family = "element:Au";
    const spread = dealRound(
      [
        goldSymbol,
        goldAtomic,
        ...Array.from({ length: 5 }, (_, index) => card(`fresh-${index}`, `shape-${index}`)),
      ],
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
    choices: ["x", "y", "z", "w"],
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
