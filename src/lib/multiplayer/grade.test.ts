import assert from "node:assert/strict";
import { describe, it } from "node:test";
import type { Question } from "../types.ts";
import { boardCallouts, gradeLockedAnswer, standingsFromResults } from "./grade.ts";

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

  it("splits a dual art lock across title and artist", () => {
    const art = {
      ...question,
      topic: "Art pieces",
      answers: ["The Starry Night"],
      choices: ["The Starry Night", "Sunflowers", "Irises", "The Bedroom"],
      fields: [
        {
          key: "artist",
          label: "Artist",
          icon: "artist",
          answers: ["Vincent van Gogh", "Van Gogh"],
          choices: ["Vincent van Gogh", "Picasso", "Monet", "Matisse"],
          kind: "name",
        },
      ],
    } as Question;
    const payload = JSON.stringify({
      parts: [
        { k: "title", i: "Starry Night", m: "t" },
        { k: "artist", i: "Picasso", m: "c" },
      ],
    });
    const graded = gradeLockedAnswer(art, payload, "type");
    assert.equal(graded.status, "close");
    assert.ok(graded.delta > 0);
    assert.equal(graded.summary, "Starry Night · Picasso");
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
    assert.equal(standings[0]?.previousRank, 1);
    assert.equal(standings[1]?.id, "b");
    assert.equal(standings[1]?.previousRank, 2);
    assert.equal(standings[1]?.streak, 0);
  });

  it("records a rank swap for the board animation", () => {
    const standings = standingsFromResults(
      [
        { id: "a", name: "Ada", score: 30, streak: 1, typedPoints: 30 },
        { id: "b", name: "Bea", score: 0, streak: 0, typedPoints: 0 },
      ],
      [
        { id: "a", status: "wrong", delta: 0, mode: "type" },
        { id: "b", status: "correct", delta: 50, mode: "type" },
      ],
    );
    assert.equal(standings[0]?.id, "b");
    assert.equal(standings[0]?.previousRank, 2);
    assert.equal(standings[1]?.id, "a");
    assert.equal(standings[1]?.previousRank, 1);
    const shout = boardCallouts(standings);
    assert.equal(shout.einstein?.id, "b");
    assert.equal(shout.hoohoo?.id, "a");
  });

  it("stays quiet when the top and bottom do not change", () => {
    const standings = standingsFromResults(
      [
        { id: "a", name: "Ada", score: 50, streak: 1, typedPoints: 50 },
        { id: "b", name: "Bea", score: 10, streak: 0, typedPoints: 0 },
      ],
      [
        { id: "a", status: "correct", delta: 30, mode: "type" },
        { id: "b", status: "correct", delta: 20, mode: "type" },
      ],
    );
    const shout = boardCallouts(standings);
    assert.equal(shout.einstein, undefined);
    assert.equal(shout.hoohoo, undefined);
  });
});
