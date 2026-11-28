import {
  MAX_DIFFICULTY,
  type Category,
  type ImageTopic,
  type MapTopic,
  type Question,
} from "./types.ts";

export type TimerSeconds = 0 | 5 | 10;

export type PlayMode = "single" | "multi";

export type RoundSettings = {
  categories: Category[];
  imageTopics: ImageTopic[];
  mapTopics: MapTopic[];
  count: number;
  minDifficulty: number;
  maxDifficulty: number;
  /** Per-question countdown; 0 means no timer. */
  timerSeconds?: TimerSeconds;
  /** Multiplayer is stored, but play is still single-player until it is wired. */
  playMode?: PlayMode;
};

export function bucketKey(question: Question): string {
  if (question.category === "Maps") return `Maps:${question.topic ?? question.subtype ?? "maps"}`;
  if (question.category === "Images") return `Images:${question.topic ?? question.subtype ?? "images"}`;
  return question.category;
}

export function poolFor(questions: Question[], settings: RoundSettings): Question[] {
  const selected = new Set(settings.categories);
  const imageTopics = new Set(settings.imageTopics ?? []);
  const topics = new Set(settings.mapTopics);
  const low = Math.min(settings.minDifficulty, settings.maxDifficulty);
  const high = Math.max(settings.minDifficulty, settings.maxDifficulty);
  return questions.filter((question) => {
    if (question.difficulty < low || question.difficulty > high) return false;
    if (question.category === "Maps") {
      return Boolean(question.topic && topics.has(question.topic as MapTopic));
    }
    if (question.category === "Images") {
      return Boolean(question.topic && imageTopics.has(question.topic as ImageTopic));
    }
    return selected.has(question.category);
  });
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
 * then a subject (or Maps topic) not yet used so mixed rounds feel balanced.
 */
export function dealRound(
  questions: Question[],
  settings: RoundSettings,
  random: () => number = Math.random,
): Question[] {
  const pool = poolFor(questions, settings);
  if (pool.length === 0) return [];
  let remaining = shuffle(pool, random);
  const picked: Question[] = [];
  const families = new Map<string, number>();
  const subtypes = new Map<string, number>();
  const buckets = new Map<string, number>();

  while (picked.length < settings.count) {
    if (remaining.length === 0) {
      remaining = shuffle(pool, random);
    }
    let best = 0;
    let bestRank: [number, number, number] | null = null;
    for (let index = 0; index < remaining.length; index++) {
      const question = remaining[index];
      const rank: [number, number, number] = [
        question.subtype ? (subtypes.get(question.subtype) ?? 0) : 0,
        question.family ? (families.get(question.family) ?? 0) : 0,
        buckets.get(bucketKey(question)) ?? 0,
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
    const bucket = bucketKey(question);
    buckets.set(bucket, (buckets.get(bucket) ?? 0) + 1);
    picked.push(question);
  }
  return picked;
}

export function scoreLine(earned: number, available: number): string {
  if (available <= 0) return "No questions in that mix.";
  const ratio = earned / available;
  if (earned >= available) return "Full marks. The bar is buying.";
  if (ratio >= 0.8) return "A formidable round.";
  if (ratio >= 0.6) return "Respectable. Stay for the next one.";
  if (ratio >= 0.4) return "Halfway to glory.";
  return "The quizmaster wins this one. Have a crisp.";
}

export function difficultyLabel(level: number): string {
  const clamped = Math.min(MAX_DIFFICULTY, Math.max(1, level));
  return `Level ${clamped}`;
}

export function subjectLine(question: Question): string {
  if ((question.category === "Maps" || question.category === "Images") && question.topic) {
    return question.topic;
  }
  return question.category;
}
