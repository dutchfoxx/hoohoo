import { isChoiceCorrect } from "../choices.ts";
import { matchAnswer } from "../match.ts";
import { markPoints, type AnswerMode, type MarkStatus } from "../scoring.ts";
import type { Question } from "../types.ts";
import type { PlayerResult, Standing } from "./protocol.ts";

export function gradeLockedAnswer(
  question: Question,
  input: string,
  mode: AnswerMode,
): { status: MarkStatus; delta: number } {
  const trimmed = input.trim();
  if (!trimmed) {
    return { status: "passed", delta: 0 };
  }
  const status: MarkStatus =
    mode === "choice"
      ? isChoiceCorrect(trimmed, question)
        ? "correct"
        : "wrong"
      : matchAnswer(trimmed, question).status;
  return { status, delta: markPoints({ status, mode, difficulty: question.difficulty }) };
}

export function standingsFromResults(
  previous: { id: string; name: string; score: number; streak: number; typedPoints: number }[],
  results: { id: string; status: MarkStatus; delta: number; mode: AnswerMode }[],
): Standing[] {
  const byId = new Map(results.map((result) => [result.id, result]));
  const scored = previous.map((player) => {
    const result = byId.get(player.id);
    const correct = result?.status === "correct";
    return {
      id: player.id,
      name: player.name,
      score: player.score + (result?.delta ?? 0),
      previousRank: undefined as number | undefined,
      streak: correct ? player.streak + 1 : 0,
      typedPoints: player.typedPoints + (result?.mode === "type" && correct ? (result.delta ?? 0) : 0),
    };
  });
  scored.sort((a, b) => b.score - a.score || a.name.localeCompare(b.name));
  return scored.map((player, index) => ({ ...player, rank: index + 1 }));
}

export function toPlayerResults(
  answers: { id: string; name: string; input: string; mode: AnswerMode }[],
  grades: Map<string, { status: MarkStatus; delta: number }>,
  standings: Standing[],
): PlayerResult[] {
  return answers.map((answer) => {
    const grade = grades.get(answer.id) ?? { status: "passed" as const, delta: 0 };
    const standing = standings.find((item) => item.id === answer.id);
    return {
      id: answer.id,
      name: answer.name,
      input: answer.input,
      status: grade.status,
      mode: answer.mode,
      delta: grade.delta,
      score: standing?.score ?? 0,
      rank: standing?.rank ?? 0,
    };
  });
}
