import assert from "node:assert/strict";
import { describe, it } from "node:test";
import type { Question } from "../types.ts";
import { gradeLockedAnswer, standingsFromResults } from "./grade.ts";

const question = {
  id: "q1",
  category: "Geography",
  difficulty: 2,
  prompt: "Capital of France?",
  answers: ["Paris"],
  choices: ["Paris", "Lyon", "Lille", "Nice"],
  kind: "place",
} as Question;

describe("multiplayer grading", () => {
  it("pays a typed hit and a wrong multiple-choice", () => {
    assert.equal(gradeLockedAnswer(question, "paris", "type").status, "correct");
    assert.ok(gradeLockedAnswer(question, "paris", "type").delta > 0);
    assert.equal(gradeLockedAnswer(question, "Lyon", "choice").status, "wrong");
    assert.ok(gradeLockedAnswer(question, "Lyon", "choice").delta < 0);
    assert.equal(gradeLockedAnswer(question, "", "type").status, "passed");
  });

  it("ranks standings by score", () => {
    const standings = standingsFromResults(
      [
        { id: "a", name: "Ada", score: 0, streak: 0, typedPoints: 0 },
        { id: "b", name: "Bea", score: 0, streak: 1, typedPoints: 0 },
      ],
      [
        { id: "a", status: "correct", delta: 30, mode: "type" },
        { id: "b", status: "wrong", delta: 0, mode: "type" },
      ],
    );
    assert.equal(standings[0]?.id, "a");
    assert.equal(standings[0]?.streak, 1);
    assert.equal(standings[1]?.streak, 0);
  });
});
