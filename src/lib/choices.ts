import { normalize } from "./match.ts";
import { shuffle } from "./shuffle.ts";
import type { Question } from "./types.ts";

export function shuffleChoices(
  options: string[],
  random: () => number = Math.random,
): string[] {
  if (options.length !== 4) {
    throw new Error("Need exactly four authored choices");
  }
  return shuffle(options, random);
}

/** Shuffle the question's four authored options. */
export function buildFourChoices(
  question: Question,
  random: () => number = Math.random,
): string[] {
  const options = question.choices ?? [];
  if (options.length !== 4) {
    throw new Error(`Question is missing four authored choices: ${question.prompt}`);
  }
  return shuffleChoices(options, random);
}

export function isAnswerChoiceCorrect(choice: string, answers: string[]): boolean {
  const picked = normalize(choice);
  if (!picked) return false;
  return answers.some((answer) => normalize(answer) === picked);
}

/**
 * A pick is correct when it folds to an accepted answer.
 * Same `normalize` as typed matching, without typo tolerance, so a near foil stays wrong.
 */
export function isChoiceCorrect(choice: string, question: Question): boolean {
  return isAnswerChoiceCorrect(choice, question.answers);
}
