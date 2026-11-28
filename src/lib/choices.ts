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

/** Shuffle the question's four authored options. */
export function buildFourChoices(
  question: Question,
  _bank?: Question[],
  random: () => number = Math.random,
): string[] {
  const options = question.choices ?? [];
  if (options.length !== 4) {
    throw new Error(`Question is missing four authored choices: ${question.prompt}`);
  }
  return shuffle(options, random);
}

export function isChoiceCorrect(choice: string, question: Question): boolean {
  const picked = answerKey(choice);
  return question.answers.some((answer) => answerKey(answer) === picked);
}
