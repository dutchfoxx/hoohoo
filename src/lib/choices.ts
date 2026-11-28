import { normalize } from "./match.ts";
import { shuffle } from "./shuffle.ts";
import type { Question } from "./types.ts";

/** Shuffle the question's four authored options. */
export function buildFourChoices(
  question: Question,
  random: () => number = Math.random,
): string[] {
  const options = question.choices ?? [];
  if (options.length !== 4) {
    throw new Error(`Question is missing four authored choices: ${question.prompt}`);
  }
  return shuffle(options, random);
}

/**
 * A pick is correct when it folds to an accepted answer.
 * Same `normalize` as typed matching, without typo tolerance, so a near foil stays wrong.
 */
export function isChoiceCorrect(choice: string, question: Question): boolean {
  const picked = normalize(choice);
  if (!picked) return false;
  return question.answers.some((answer) => normalize(answer) === picked);
}
