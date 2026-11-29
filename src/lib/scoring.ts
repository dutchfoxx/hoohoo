export type AnswerMode = "type" | "choice" | "pin";

export type MarkStatus = "correct" | "close" | "wrong" | "passed" | "timed";

export type RoundMark = {
  status: MarkStatus;
  mode: AnswerMode;
  difficulty: number;
};

type TierScore = {
  typedCorrect: number;
  mcqCorrect: number;
  mcqWrong: number;
};

export const TIER_SCORES: Record<1 | 2 | 3 | 4 | 5, TierScore> = {
  1: { typedCorrect: 20, mcqCorrect: 10, mcqWrong: -5 },
  2: { typedCorrect: 30, mcqCorrect: 10, mcqWrong: -5 },
  3: { typedCorrect: 50, mcqCorrect: 20, mcqWrong: -10 },
  4: { typedCorrect: 70, mcqCorrect: 30, mcqWrong: -15 },
  5: { typedCorrect: 100, mcqCorrect: 40, mcqWrong: -20 },
};

function clampTier(difficulty: number): 1 | 2 | 3 | 4 | 5 {
  const level = Math.min(5, Math.max(1, Math.round(difficulty))) as 1 | 2 | 3 | 4 | 5;
  return level;
}

export function tierScore(difficulty: number): TierScore {
  return TIER_SCORES[clampTier(difficulty)];
}

export function maxPointsFor(difficulty: number): number {
  return tierScore(difficulty).typedCorrect;
}

/** Distance score for Pin the capital: 100 on the spot, 0 at the far edge, never negative.
 *  The 100-point zone is a fraction of the country, so a fitted Singapore is not easier than Russia. */
export function pinCapitalPoints(distance: number, maxDistance: number): number {
  if (!(maxDistance > 0) || !(distance >= 0)) return 0;
  const snap = maxDistance * 0.03;
  if (distance <= snap) return 100;
  const t = Math.min(1, (distance - snap) / (maxDistance - snap));
  return Math.max(0, Math.round(100 * (1 - t)));
}

/** Hoohoo-adjacent only below half the points on offer. */
export function pinCapitalStatus(points: number, maxPoints = 100): "correct" | "close" | "wrong" {
  const max = maxPoints > 0 ? maxPoints : 100;
  if (!(points > 0)) return "wrong";
  if (points < max * 0.5) return "close";
  return "correct";
}

export function cardMaxPoints(question: { difficulty: number; pinMax?: number }): number {
  return question.pinMax ?? maxPointsFor(question.difficulty);
}

/** Visual tier for stake pills — driven by points on offer, not question difficulty. */
export function stakeColorTier(points: number): 1 | 2 | 3 | 4 | 5 {
  const stake = Math.max(0, points);
  if (stake <= 10) return 1;
  if (stake <= 20) return 2;
  if (stake <= 30) return 3;
  if (stake <= 50) return 4;
  return 5;
}

/** Points on offer for a correct answer in the current mode. */
export function stakePoints(difficulty: number, mode: AnswerMode): number {
  const tier = tierScore(difficulty);
  return mode === "choice" ? tier.mcqCorrect : tier.typedCorrect;
}

/** One field on a double-answer card is worth half the full stake, rounded. */
export function fieldStakePoints(difficulty: number, mode: AnswerMode, fieldCount = 2): number {
  if (fieldCount <= 1) return stakePoints(difficulty, mode);
  return Math.round(stakePoints(difficulty, mode) / fieldCount);
}

export function fieldMarkPoints(
  mark: RoundMark,
  fieldCount = 2,
): number {
  if (fieldCount <= 1) return markPoints(mark);
  return Math.round(markPoints(mark) / fieldCount);
}

export function markPoints(mark: RoundMark): number {
  const tier = tierScore(mark.difficulty);
  if (mark.status === "passed" || mark.status === "timed" || mark.status === "close") return 0;
  if (mark.status === "correct") {
    return mark.mode === "choice" ? tier.mcqCorrect : tier.typedCorrect;
  }
  if (mark.status === "wrong") {
    return mark.mode === "choice" ? tier.mcqWrong : 0;
  }
  return 0;
}

export function formatPoints(total: number): string {
  return String(Math.trunc(total));
}

export function formatSignedPoints(total: number): string {
  if (total > 0) return `+${formatPoints(total)}`;
  return formatPoints(total);
}
