import assert from "node:assert/strict";
import { describe, it } from "node:test";
import {
  cardMaxPoints,
  formatPoints,
  formatSignedPoints,
  markPoints,
  maxPointsFor,
  pinCapitalPoints,
  pinCapitalStatus,
  stakeColorTier,
  stakePoints,
  fieldStakePoints,
  tierScore,
} from "./scoring.ts";

describe("scoring matrix", () => {
  it("pays typed answers more than multichoice", () => {
    assert.equal(markPoints({ status: "correct", mode: "type", difficulty: 1 }), 20);
    assert.equal(markPoints({ status: "correct", mode: "type", difficulty: 2 }), 30);
    assert.equal(markPoints({ status: "correct", mode: "type", difficulty: 3 }), 50);
    assert.equal(markPoints({ status: "correct", mode: "type", difficulty: 4 }), 70);
    assert.equal(markPoints({ status: "correct", mode: "type", difficulty: 5 }), 100);
  });

  it("pays multichoice less and docks a wrong pick", () => {
    assert.equal(markPoints({ status: "correct", mode: "choice", difficulty: 1 }), 10);
    assert.equal(markPoints({ status: "wrong", mode: "choice", difficulty: 1 }), -5);
    assert.equal(markPoints({ status: "correct", mode: "choice", difficulty: 2 }), 10);
    assert.equal(markPoints({ status: "wrong", mode: "choice", difficulty: 2 }), -5);
    assert.equal(markPoints({ status: "correct", mode: "choice", difficulty: 3 }), 20);
    assert.equal(markPoints({ status: "wrong", mode: "choice", difficulty: 3 }), -10);
    assert.equal(markPoints({ status: "correct", mode: "choice", difficulty: 4 }), 30);
    assert.equal(markPoints({ status: "wrong", mode: "choice", difficulty: 4 }), -15);
    assert.equal(markPoints({ status: "correct", mode: "choice", difficulty: 5 }), 40);
    assert.equal(markPoints({ status: "wrong", mode: "choice", difficulty: 5 }), -20);
  });

  it("scores skip, time, close, and a typed miss as zero", () => {
    for (const difficulty of [1, 2, 3, 4, 5]) {
      assert.equal(markPoints({ status: "passed", mode: "type", difficulty }), 0);
      assert.equal(markPoints({ status: "passed", mode: "choice", difficulty }), 0);
      assert.equal(markPoints({ status: "timed", mode: "type", difficulty }), 0);
      assert.equal(markPoints({ status: "timed", mode: "choice", difficulty }), 0);
      assert.equal(markPoints({ status: "close", mode: "type", difficulty }), 0);
      assert.equal(markPoints({ status: "wrong", mode: "type", difficulty }), 0);
    }
  });

  it("uses typed-correct as the card maximum", () => {
    assert.equal(maxPointsFor(1), 20);
    assert.equal(maxPointsFor(5), 100);
    assert.equal(tierScore(3).mcqCorrect, 20);
  });

  it("maps stake pill colour from points, not difficulty", () => {
    assert.equal(stakeColorTier(stakePoints(5, "choice")), 4);
    assert.equal(stakeColorTier(stakePoints(5, "type")), 5);
    assert.equal(stakeColorTier(stakePoints(1, "choice")), 1);
    assert.equal(stakeColorTier(stakePoints(3, "choice")), 2);
    assert.equal(stakeColorTier(0), 1);
  });

  it("shows the stake for typed or multichoice", () => {
    assert.equal(stakePoints(1, "type"), 20);
    assert.equal(stakePoints(5, "type"), 100);
    assert.equal(stakePoints(1, "choice"), 10);
    assert.equal(stakePoints(5, "choice"), 40);
  });

  it("halves the stake on a two-field card", () => {
    assert.equal(fieldStakePoints(3, "type", 2), 25);
    assert.equal(fieldStakePoints(3, "choice", 2), 10);
    assert.equal(fieldStakePoints(1, "choice", 2), 5);
  });

  it("scores pin-the-capital by distance with a 100-to-0 scale and no negatives", () => {
    assert.equal(pinCapitalPoints(0, 200), 100);
    assert.equal(pinCapitalPoints(4, 200), 100);
    assert.equal(pinCapitalPoints(6, 200), 100);
    assert.ok(pinCapitalPoints(6, 40) < 100, "small countries use a smaller 100-point zone");
    assert.equal(pinCapitalPoints(200, 200), 0);
    assert.equal(pinCapitalPoints(400, 200), 0);
    assert.equal(pinCapitalPoints(-1, 200), 0);
    const mid = pinCapitalPoints(100, 200);
    assert.ok(mid > 0 && mid < 100, `mid-distance should be partial, got ${mid}`);
    assert.equal(cardMaxPoints({ difficulty: 2, pinMax: 100 }), 100);
    assert.equal(cardMaxPoints({ difficulty: 2 }), 30);
    assert.equal(pinCapitalStatus(100, 100), "correct");
    assert.equal(pinCapitalStatus(50, 100), "correct");
    assert.equal(pinCapitalStatus(49, 100), "close");
    assert.equal(pinCapitalStatus(1, 100), "close");
    assert.equal(pinCapitalStatus(0, 100), "wrong");
  });

  it("formats signed point deltas for the verdict line", () => {
    assert.equal(formatPoints(0), "0");
    assert.equal(formatPoints(70), "70");
    assert.equal(formatSignedPoints(20), "+20");
    assert.equal(formatSignedPoints(-15), "-15");
    assert.equal(formatSignedPoints(0), "0");
  });
});
