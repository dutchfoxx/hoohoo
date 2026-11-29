import { shuffle } from "./shuffle.ts";
import {
  MAX_DIFFICULTY,
  type AudioTopic,
  type Category,
  type ImageTopic,
  type MapTopic,
  type Question,
} from "./types.ts";

export type TimerSeconds = 0 | 10 | 15 | 20;

export type PlayMode = "single" | "multi";

export type RoundSettings = {
  categories: Category[];
  imageTopics: ImageTopic[];
  mapTopics: MapTopic[];
  audioTopics?: AudioTopic[];
  count: number;
  minDifficulty: number;
  maxDifficulty: number;
  /** Per-question countdown; 0 means no timer. */
  timerSeconds?: TimerSeconds;
  playMode?: PlayMode;
};

export function bucketKey(question: Question): string {
  if (question.category === "Maps") return `Maps:${question.topic ?? question.subtype ?? "maps"}`;
  if (question.category === "Images") return `Images:${question.topic ?? question.subtype ?? "images"}`;
  if (question.category === "Audio") return `Audio:${question.topic ?? question.subtype ?? "audio"}`;
  return question.category;
}

/** Play section: typed General vs picture Images vs picture Maps vs spoken Audio. */
export function sectionKey(
  question: Pick<Question, "category">,
): "Maps" | "Images" | "Audio" | "General" {
  if (question.category === "Maps") return "Maps";
  if (question.category === "Images") return "Images";
  if (question.category === "Audio") return "Audio";
  return "General";
}

function rankBetter(left: readonly number[], right: readonly number[]): boolean {
  for (let index = 0; index < left.length; index++) {
    const a = left[index] ?? 0;
    const b = right[index] ?? 0;
    if (a !== b) return a < b;
  }
  return false;
}

function rankFresh(rank: readonly number[]): boolean {
  return rank.every((value) => value === 0);
}

export type PoolCard = Pick<Question, "category" | "difficulty"> & { topic?: string };

export function poolFor<T extends PoolCard>(questions: readonly T[], settings: RoundSettings): T[] {
  const selected = new Set(settings.categories);
  const imageTopics = new Set(settings.imageTopics ?? []);
  const topics = new Set(settings.mapTopics);
  const audioTopics = new Set(settings.audioTopics ?? []);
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
    if (question.category === "Audio") {
      return Boolean(question.topic && audioTopics.has(question.topic as AudioTopic));
    }
    return selected.has(question.category);
  });
}

/**
 * Draw a round. Spend each question at most once until the pool is exhausted,
 * then prefer a fresh shape and fact, then rotate General / Images / Maps / Audio,
 * then difficulty inside the chosen band, then subject (or picture topic).
 * Ties avoid repeating the last section, subject, or level back-to-back.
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
  const seenIds = new Set<string>();
  const families = new Map<string, number>();
  const subtypes = new Map<string, number>();
  const sections = new Map<string, number>();
  const difficulties = new Map<number, number>();
  const buckets = new Map<string, number>();

  while (picked.length < settings.count) {
    if (remaining.length === 0) {
      const unused = pool.filter((question) => !seenIds.has(question.id));
      remaining = shuffle(unused.length > 0 ? unused : pool, random);
    }
    const last = picked[picked.length - 1];
    const lastSection = last ? sectionKey(last) : null;
    const lastBucket = last ? bucketKey(last) : null;
    const lastDifficulty = last?.difficulty;
    let best = 0;
    let bestRank: number[] | null = null;
    for (let index = 0; index < remaining.length; index++) {
      const question = remaining[index];
      const section = sectionKey(question);
      const bucket = bucketKey(question);
      const rank = [
        question.subtype ? (subtypes.get(question.subtype) ?? 0) : 0,
        question.family ? (families.get(question.family) ?? 0) : 0,
        sections.get(section) ?? 0,
        difficulties.get(question.difficulty) ?? 0,
        buckets.get(bucket) ?? 0,
        lastSection && section === lastSection ? 1 : 0,
        lastBucket && bucket === lastBucket ? 1 : 0,
        lastDifficulty === question.difficulty ? 1 : 0,
      ];
      if (bestRank === null || rankBetter(rank, bestRank)) {
        best = index;
        bestRank = rank;
        if (rankFresh(rank)) break;
      }
    }
    const question = remaining.splice(best, 1)[0];
    if (question.subtype) subtypes.set(question.subtype, (subtypes.get(question.subtype) ?? 0) + 1);
    if (question.family) families.set(question.family, (families.get(question.family) ?? 0) + 1);
    const section = sectionKey(question);
    sections.set(section, (sections.get(section) ?? 0) + 1);
    difficulties.set(question.difficulty, (difficulties.get(question.difficulty) ?? 0) + 1);
    const bucket = bucketKey(question);
    buckets.set(bucket, (buckets.get(bucket) ?? 0) + 1);
    seenIds.add(question.id);
    picked.push(question);
  }
  return picked;
}

export function scoreLine(earned: number, available: number): string {
  if (available <= 0) return "No questions in that mix.";
  const ratio = earned / available;
  if (earned >= available) return "Full marks. Not a hoohoo in sight.";
  if (ratio >= 0.8) return "Your brain held. Barely a hoohoo among you.";
  if (ratio >= 0.6) return "You escaped hoohoo-hood. Just.";
  if (ratio >= 0.4) return "Hoohoo adjacent.";
  return "You're the hoohoo.";
}

export function difficultyLabel(level: number): string {
  const clamped = Math.min(MAX_DIFFICULTY, Math.max(1, level));
  return `Level ${clamped}`;
}

export function subjectLine(question: Question): string {
  if (
    (question.category === "Maps" ||
      question.category === "Images" ||
      question.category === "Audio") &&
    question.topic
  ) {
    return question.topic;
  }
  return question.category;
}
