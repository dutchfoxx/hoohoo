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

/**
 * Draw a round. Prefer a question shape not yet used, then a fact not yet used,
 * then a category not yet used so mixed rounds feel balanced across subjects.
 */
export function dealRound(
  questions: Question[],
  settings: RoundSettings,
  random: () => number = Math.random,
): Question[] {
  const remaining = shuffle(poolFor(questions, settings), random);
  const picked: Question[] = [];
  const families = new Map<string, number>();
  const subtypes = new Map<string, number>();
  const categories = new Map<Category, number>();

  while (picked.length < settings.count && remaining.length > 0) {
    let best = 0;
    let bestRank: [number, number, number] | null = null;
    for (let index = 0; index < remaining.length; index++) {
      const question = remaining[index];
      const rank: [number, number, number] = [
        question.subtype ? (subtypes.get(question.subtype) ?? 0) : 0,
        question.family ? (families.get(question.family) ?? 0) : 0,
        categories.get(question.category) ?? 0,
      ];
      if (
        bestRank === null ||
        rank[0] < bestRank[0] ||
        (rank[0] === bestRank[0] && rank[1] < bestRank[1]) ||
        (rank[0] === bestRank[0] && rank[1] === bestRank[1] && rank[2] < bestRank[2])
      ) {
        best = index;
        bestRank = rank;
        if (rank[0] === 0 && rank[1] === 0 && rank[2] === 0) break;
      }
    }
    const question = remaining.splice(best, 1)[0];
    if (question.subtype) subtypes.set(question.subtype, (subtypes.get(question.subtype) ?? 0) + 1);
    if (question.family) families.set(question.family, (families.get(question.family) ?? 0) + 1);
    categories.set(question.category, (categories.get(question.category) ?? 0) + 1);
    picked.push(question);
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
