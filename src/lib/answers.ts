import { isAnswerChoiceCorrect, shuffleChoices } from "./choices.ts";
import { matchAnswer } from "./match.ts";
import {
  fieldMarkPoints,
  fieldStakePoints,
  type AnswerMode,
  type MarkStatus,
} from "./scoring.ts";
import type { AnswerField, AnswerFieldIcon, Question } from "./types.ts";

export type FieldLock = {
  key: string;
  input: string;
  mode: AnswerMode;
};

export type FieldGrade = FieldLock & {
  status: MarkStatus;
  delta: number;
  canonical: string;
};

const TITLE_PRESETS: Record<string, { key: string; label: string; icon: AnswerFieldIcon }> = {
  "Art pieces": { key: "title", label: "Art piece name", icon: "frame" },
};

export function answerFields(question: Pick<Question, "answers" | "choices" | "kind" | "surname" | "fields" | "topic">): AnswerField[] {
  const extras = question.fields ?? [];
  if (extras.length === 0) {
    return [
      {
        key: "answer",
        label: "Answer",
        answers: question.answers,
        choices: question.choices,
        kind: question.kind,
        surname: question.surname,
      },
    ];
  }
  const preset = question.topic ? TITLE_PRESETS[question.topic] : undefined;
  return [
    {
      key: preset?.key ?? "title",
      label: preset?.label ?? "Answer",
      icon: preset?.icon,
      answers: question.answers,
      choices: question.choices,
      kind: question.kind,
      surname: question.surname,
    },
    ...extras,
  ];
}

export function isDoubleAnswer(question: Pick<Question, "fields">): boolean {
  return (question.fields?.length ?? 0) > 0;
}

export function revealLines(question: Pick<Question, "answers" | "choices" | "kind" | "surname" | "fields" | "topic">): string[] {
  return answerFields(question).map((field) => field.answers[0] ?? "");
}

export function revealAnswer(question: Pick<Question, "answers" | "choices" | "kind" | "surname" | "fields" | "topic">): string {
  return revealLines(question).filter(Boolean).join(" · ");
}

export function encodeDualLock(locks: FieldLock[]): string {
  return JSON.stringify({
    parts: locks.map((lock) => ({
      k: lock.key,
      i: lock.input,
      m: lock.mode === "choice" ? "c" : lock.mode === "pin" ? "p" : "t",
    })),
  });
}

export function decodeDualLock(raw: string): FieldLock[] | null {
  const trimmed = raw.trim();
  if (!trimmed.startsWith("{")) return null;
  try {
    const parsed = JSON.parse(trimmed) as {
      parts?: { k?: unknown; i?: unknown; m?: unknown }[];
    };
    if (!Array.isArray(parsed.parts) || parsed.parts.length === 0) return null;
    const locks: FieldLock[] = [];
    for (const part of parsed.parts) {
      if (typeof part.k !== "string" || typeof part.i !== "string") return null;
      const mode: AnswerMode = part.m === "c" ? "choice" : part.m === "p" ? "pin" : "type";
      locks.push({ key: part.k, input: part.i, mode });
    }
    return locks;
  } catch {
    return null;
  }
}

export function overallLockMode(locks: FieldLock[]): AnswerMode {
  if (locks.some((lock) => lock.mode === "pin")) return "pin";
  if (locks.some((lock) => lock.mode === "type" && lock.input.trim())) return "type";
  if (locks.some((lock) => lock.mode === "choice")) return "choice";
  return "type";
}

function gradeOneField(
  question: Question,
  field: AnswerField,
  lock: FieldLock | undefined,
  fieldCount: number,
): FieldGrade {
  const canonical = field.answers[0] ?? "";
  const input = lock?.input.trim() ?? "";
  const mode: AnswerMode = lock?.mode === "choice" ? "choice" : "type";
  if (!input) {
    return {
      key: field.key,
      input: "",
      mode,
      status: "passed",
      delta: 0,
      canonical,
    };
  }
  const status: MarkStatus =
    mode === "choice"
      ? isAnswerChoiceCorrect(input, field.answers)
        ? "correct"
        : "wrong"
      : matchAnswer(input, {
          prompt: question.prompt,
          answers: field.answers,
          kind: field.kind ?? question.kind,
          surname: field.surname,
        }).status;
  return {
    key: field.key,
    input,
    mode,
    status,
    delta: fieldMarkPoints({ status, mode, difficulty: question.difficulty }, fieldCount),
    canonical,
  };
}

export function combineFieldStatus(fields: { status: MarkStatus }[]): MarkStatus {
  if (fields.length === 0) return "passed";
  if (fields.every((field) => field.status === "timed")) return "timed";
  if (fields.every((field) => field.status === "passed")) return "passed";
  if (fields.every((field) => field.status === "correct")) return "correct";
  if (fields.some((field) => field.status === "correct")) return "close";
  if (fields.some((field) => field.status === "close")) return "close";
  if (fields.some((field) => field.status === "timed")) return "timed";
  return "wrong";
}

export function gradeDoubleAnswer(
  question: Question,
  locks: FieldLock[],
): {
  status: MarkStatus;
  mode: AnswerMode;
  delta: number;
  typedDelta: number;
  fields: FieldGrade[];
  summary: string;
} {
  const fields = answerFields(question);
  const byKey = new Map(locks.map((lock) => [lock.key, lock]));
  const graded = fields.map((field) => gradeOneField(question, field, byKey.get(field.key), fields.length));
  const delta = graded.reduce((sum, field) => sum + field.delta, 0);
  const typedDelta = graded
    .filter((field) => field.mode === "type" && field.status === "correct")
    .reduce((sum, field) => sum + field.delta, 0);
  return {
    status: combineFieldStatus(graded),
    mode: overallLockMode(graded),
    delta,
    typedDelta,
    fields: graded,
    summary: graded.map((field) => field.input).filter(Boolean).join(" · "),
  };
}

export function fieldStakes(difficulty: number, fieldCount: number) {
  return {
    typed: fieldStakePoints(difficulty, "type", fieldCount),
    choice: fieldStakePoints(difficulty, "choice", fieldCount),
  };
}

export function shuffleFieldChoices(
  field: Pick<AnswerField, "choices">,
  random: () => number = Math.random,
): string[] {
  return shuffleChoices(field.choices, random);
}
