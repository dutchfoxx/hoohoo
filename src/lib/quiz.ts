import type { Category, Question } from "./types";

export type RoundSettings = {
  categories: Category[];
  count: number;
  minDifficulty: number;
  maxDifficulty: number;
};

export function poolFor(questions: Question[], settings: RoundSettings): Question[] {
  const selected = new Set(settings.categories);
  const low = Math.min(settings.minDifficulty, settings.maxDifficulty);
  const high = Math.max(settings.minDifficulty, settings.maxDifficulty);
  return questions.filter(
    (question) =>
      selected.has(question.category) &&
      question.difficulty >= low &&
      question.difficulty <= high,
  );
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

/** Draw a round, preferring not to ask two questions that share a fact. */
export function dealRound(
  questions: Question[],
  settings: RoundSettings,
  random: () => number = Math.random,
): Question[] {
  const shuffled = shuffle(poolFor(questions, settings), random);
  const picked: Question[] = [];
  const seenFamilies = new Set<string>();
  const deferred: Question[] = [];
  for (const question of shuffled) {
    if (question.family && seenFamilies.has(question.family)) {
      deferred.push(question);
      continue;
    }
    if (question.family) seenFamilies.add(question.family);
    picked.push(question);
    if (picked.length === settings.count) return picked;
  }
  for (const question of shuffle(deferred, random)) {
    picked.push(question);
    if (picked.length === settings.count) break;
  }
  return picked;
}

export function scoreLine(correct: number, total: number): string {
  if (total <= 0) return "No questions in that round.";
  const ratio = correct / total;
  if (ratio === 1) return "Full marks. The bar is buying.";
  if (ratio >= 0.8) return "A formidable round.";
  if (ratio >= 0.6) return "Respectable. Stay for the next one.";
  if (ratio >= 0.4) return "Halfway to glory.";
  return "The quizmaster wins this one. Have a crisp.";
}

export const DIFFICULTY_LABELS = [
  "Opening",
  "Easy",
  "Steady",
  "Pub regular",
  "Proper quiz",
  "Tricky",
  "Keen",
  "Specialist",
  "Fiendish",
  "Wipeout",
] as const;

export function difficultyLabel(level: number): string {
  return DIFFICULTY_LABELS[Math.min(10, Math.max(1, level)) - 1] ?? "Quiz";
}
