import {
  answerFields,
  decodeDualLock,
  gradeDoubleAnswer,
  isDoubleAnswer,
  type FieldLock,
} from "../answers.ts";
import { isChoiceCorrect } from "../choices.ts";
import { matchAnswer } from "../match.ts";
import { markPoints, type AnswerMode, type MarkStatus } from "../scoring.ts";
import type { Question } from "../types.ts";
import type { PlayerResult, Standing } from "./protocol.ts";

export function gradeLockedAnswer(
  question: Question,
  input: string,
  mode: AnswerMode,
): { status: MarkStatus; delta: number; typedDelta: number; mode: AnswerMode; summary: string } {
  const trimmed = input.trim();
  if (isDoubleAnswer(question)) {
    const parsed = decodeDualLock(trimmed);
    const fields = answerFields(question);
    const locks: FieldLock[] =
      parsed ??
      fields.map((field, index) => ({
        key: field.key,
        input: index === 0 ? trimmed : "",
        mode,
      }));
    const graded = gradeDoubleAnswer(question, locks);
    return {
      status: graded.status,
      delta: graded.delta,
      typedDelta: graded.typedDelta,
      mode: graded.mode,
      summary: graded.summary,
    };
  }
  if (!trimmed) {
    return { status: "passed", delta: 0, typedDelta: 0, mode, summary: "" };
  }
  const status: MarkStatus =
    mode === "choice"
      ? isChoiceCorrect(trimmed, question)
        ? "correct"
        : "wrong"
      : matchAnswer(trimmed, question).status;
  const delta = markPoints({ status, mode, difficulty: question.difficulty });
  return {
    status,
    delta,
    typedDelta: mode === "type" && status === "correct" ? delta : 0,
    mode,
    summary: trimmed,
  };
}

export function standingsFromResults(
  previous: { id: string; name: string; score: number; streak: number; typedPoints: number }[],
  results: { id: string; status: MarkStatus; delta: number; mode: AnswerMode; typedDelta?: number }[],
): Standing[] {
  const byId = new Map(results.map((result) => [result.id, result]));
  const previousRank = new Map(
    [...previous]
      .sort((a, b) => b.score - a.score || a.name.localeCompare(b.name))
      .map((player, index) => [player.id, index + 1] as const),
  );
  const scored = previous.map((player) => {
    const result = byId.get(player.id);
    const correct = result?.status === "correct";
    return {
      id: player.id,
      name: player.name,
      score: player.score + (result?.delta ?? 0),
      previousRank: previousRank.get(player.id),
      streak: correct ? player.streak + 1 : 0,
      typedPoints:
        player.typedPoints +
        (result?.typedDelta ?? (result?.mode === "type" && correct ? (result.delta ?? 0) : 0)),
    };
  });
  scored.sort((a, b) => b.score - a.score || a.name.localeCompare(b.name));
  return scored.map((player, index) => ({ ...player, rank: index + 1 }));
}

export type BoardCallout = {
  einstein?: { id: string; name: string };
  hoohoo?: { id: string; name: string };
};

export function boardCallouts(standings: Standing[]): BoardCallout {
  if (standings.length < 2) return {};
  const ranked = [...standings].sort((a, b) => a.rank - b.rank || a.name.localeCompare(b.name));
  const first = ranked[0];
  const last = ranked[ranked.length - 1];
  if (!first || !last) return {};

  const prevFirstId = ranked.find((row) => row.previousRank === 1)?.id;
  const prevLastRank = Math.max(0, ...ranked.map((row) => row.previousRank ?? 0));
  const prevLastId = ranked.find((row) => row.previousRank === prevLastRank)?.id;

  const callout: BoardCallout = {};
  if (first.id !== prevFirstId) {
    callout.einstein = { id: first.id, name: first.name };
  }
  if (last.id !== prevLastId) {
    callout.hoohoo = { id: last.id, name: last.name };
  }
  return callout;
}

export function toPlayerResults(
  answers: { id: string; name: string; input: string; mode: AnswerMode }[],
  grades: Map<string, { status: MarkStatus; delta: number; mode?: AnswerMode; summary?: string }>,
  standings: Standing[],
): PlayerResult[] {
  return answers.map((answer) => {
    const grade = grades.get(answer.id) ?? { status: "passed" as const, delta: 0 };
    const standing = standings.find((item) => item.id === answer.id);
    return {
      id: answer.id,
      name: answer.name,
      input: grade.summary ?? answer.input,
      status: grade.status,
      mode: grade.mode ?? answer.mode,
      delta: grade.delta,
      score: standing?.score ?? 0,
      rank: standing?.rank ?? 0,
    };
  });
}
