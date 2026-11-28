export type AnswerMode = "type" | "choice";

export type MarkStatus = "correct" | "close" | "wrong" | "passed" | "timed";

export type RoundMark = {
  status: MarkStatus;
  mode: AnswerMode;
};

/** One point for a typed correct answer; half a point for a correct four-option pick. */
export function markPoints(mark: RoundMark): number {
  if (mark.status !== "correct") return 0;
  return mark.mode === "choice" ? 0.5 : 1;
}

export function formatPoints(total: number): string {
  if (Number.isInteger(total)) return String(total);
  return total.toFixed(1).replace(/\.0$/, "");
}