import assert from "node:assert/strict";
import { describe, it } from "node:test";
import {
  categoryCounts,
  exportBasename,
  filterQuestions,
  isFullBank,
  OPEN_FILTERS,
  questionsToCsv,
  questionsToJson,
} from "./browse.ts";
import type { Question } from "./types.ts";

const sample: Question[] = [
  {
    id: "b",
    category: "History",
    difficulty: 4,
    prompt: "Who?",
    answers: ["Ada", "Lovelace"],
    choices: ["Ada", "Grace", "Hedy", "Katherine"],
    kind: "name",
    note: "A note, with a comma",
  },
  {
    id: "a",
    category: "Geography",
    difficulty: 2,
    prompt: "Capital?",
    answers: ["Paris"],
    choices: ["Paris", "Lyon", "Marseille", "Toulouse"],
    kind: "place",
    family: "geo",
  },
  {
    id: "c",
    category: "Geography",
    difficulty: 5,
    prompt: "River?",
    answers: ["Nile"],
    choices: ["Nile", "Amazon", "Yangtze", "Congo"],
    kind: "place",
  },
  {
    id: "d",
    category: "Maps",
    difficulty: 2,
    prompt: "Which river is shown?",
    answers: ["Nile"],
    choices: ["Nile", "Amazon", "Yangtze", "Congo"],
    kind: "place",
    topic: "Rivers",
    image: "/maps/river-nile.svg",
  },
];

describe("browse", () => {
  it("filters by subject, difficulty, and text, then sorts without mutating the bank", () => {
    const order = sample.map((question) => question.id);
    const geography = filterQuestions(sample, { ...OPEN_FILTERS, category: "Geography" });
    assert.deepEqual(
      geography.map((question) => question.id),
      ["a", "c"],
    );
    assert.deepEqual(
      sample.map((question) => question.id),
      order,
    );

    const swapped = filterQuestions(sample, { ...OPEN_FILTERS, minDifficulty: 5, maxDifficulty: 3 });
    assert.deepEqual(
      swapped.map((question) => question.id),
      ["c", "b"],
    );

    const named = filterQuestions(sample, { ...OPEN_FILTERS, query: "  lovelace " });
    assert.deepEqual(
      named.map((question) => question.id),
      ["b"],
    );
    const fromNote = filterQuestions(sample, { ...OPEN_FILTERS, query: "comma" });
    assert.deepEqual(
      fromNote.map((question) => question.id),
      ["b"],
    );

    const rivers = filterQuestions(sample, { ...OPEN_FILTERS, category: "Maps", topic: "Rivers" });
    assert.deepEqual(
      rivers.map((question) => question.id),
      ["d"],
    );
  });

  it("counts subjects after the search and difficulty", () => {
    const counts = categoryCounts(sample, { query: "", minDifficulty: 1, maxDifficulty: 3 });
    assert.equal(counts.Geography, 1);
    assert.equal(counts.History, 0);
    assert.equal(counts.Science, 0);
  });

  it("writes a question array as json and a quoted csv", () => {
    const json = questionsToJson(sample.slice(0, 1));
    assert.ok(!json.includes("\n  "), "json download should be minified");
    const parsed = JSON.parse(json) as Question[];
    assert.equal(parsed[0]?.id, "b");
    assert.deepEqual(parsed[0]?.answers, ["Ada", "Lovelace"]);

    const csv = questionsToCsv([
      sample[0]!,
      { ...sample[1]!, surname: false },
    ]);
    const [header, history, geography] = csv.trimEnd().split("\n");
    assert.equal(
      header,
      "id,category,topic,difficulty,kind,subtype,prompt,answers,note,family,surname,image",
    );
    assert.match(history ?? "", /Ada \| Lovelace/);
    assert.match(history ?? "", /"A note, with a comma"/);
    assert.match(geography ?? "", /,false,$/);
  });

  it("names a download from the filters", () => {
    assert.equal(isFullBank(OPEN_FILTERS), true);
    assert.equal(exportBasename(OPEN_FILTERS), "the-snug-all");
    assert.equal(
      exportBasename({
        category: "Film & Television",
        topic: "all",
        query: "bond",
        minDifficulty: 5,
        maxDifficulty: 4,
      }),
      "the-snug-film-and-television-search-d4-5",
    );
    assert.equal(isFullBank({ ...OPEN_FILTERS, query: " " }), true);
  });
});
