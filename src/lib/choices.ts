import type { Question } from "./types";

function fold(input: string): string {
  return input
    .normalize("NFKD")
    .replace(/\p{M}/gu, "")
    .toLowerCase()
    .replace(/[^\p{L}\p{N}\s]/gu, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function shuffle<T>(items: T[], random: () => number): T[] {
  const copy = [...items];
  for (let index = copy.length - 1; index > 0; index--) {
    const swap = Math.floor(random() * (index + 1));
    const current = copy[index];
    copy[index] = copy[swap];
    copy[swap] = current;
  }
  return copy;
}

function answerKey(answer: string): string {
  return fold(answer);
}

/** Four options including the canonical answer; distractors are plausible answers from the bank. */
export function buildFourChoices(
  question: Question,
  bank: Question[],
  random: () => number = Math.random,
): string[] {
  const correct = question.answers[0] ?? "";
  const blocked = new Set(question.answers.map(answerKey));
  blocked.add(answerKey(correct));

  const sameShape: string[] = [];
  const sameCategory: string[] = [];
  const sameKind: string[] = [];
  const rest: string[] = [];
  const seen = new Set(blocked);

  for (const other of bank) {
    if (other.id === question.id) continue;
    const label = other.answers[0];
    if (!label) continue;
    const key = answerKey(label);
    if (seen.has(key)) continue;
    seen.add(key);
    if (other.category === question.category && other.kind === question.kind) {
      sameShape.push(label);
    } else if (other.category === question.category) {
      sameCategory.push(label);
    } else if (other.kind === question.kind) {
      sameKind.push(label);
    } else {
      rest.push(label);
    }
  }

  const pool = shuffle([...sameShape, ...sameCategory, ...sameKind, ...rest], random);
  const distractors = pool.slice(0, 3);

  return shuffle([correct, ...distractors], random);
}

export function isChoiceCorrect(choice: string, question: Question): boolean {
  const picked = answerKey(choice);
  return question.answers.some((answer) => answerKey(answer) === picked);
}