import { CATEGORIES, MAP_TOPICS, MAX_DIFFICULTY, type Category, type MapTopic, type Question } from "./types.ts";

export type BrowseFilters = {
  category: Category | "all";
  topic: MapTopic | "all";
  query: string;
  minDifficulty: number;
  maxDifficulty: number;
};

export const OPEN_FILTERS: BrowseFilters = {
  category: "all",
  topic: "all",
  query: "",
  minDifficulty: 1,
  maxDifficulty: MAX_DIFFICULTY,
};

const CATEGORY_ORDER = new Map<Category, number>(
  CATEGORIES.map((category, index) => [category, index]),
);

const TOPIC_ORDER = new Map<MapTopic, number>(MAP_TOPICS.map((topic, index) => [topic, index]));

export function difficultyBounds(min: number, max: number): { low: number; high: number } {
  return { low: Math.min(min, max), high: Math.max(min, max) };
}

export function isFullBank(filters: BrowseFilters): boolean {
  const { low, high } = difficultyBounds(filters.minDifficulty, filters.maxDifficulty);
  return (
    filters.category === "all" &&
    filters.topic === "all" &&
    filters.query.trim() === "" &&
    low === 1 &&
    high === MAX_DIFFICULTY
  );
}

function matches(question: Question, filters: BrowseFilters, query: string, low: number, high: number): boolean {
  if (filters.category !== "all" && question.category !== filters.category) return false;
  if (filters.topic !== "all") {
    if (question.category !== "Maps" || question.topic !== filters.topic) return false;
  }
  if (question.difficulty < low || question.difficulty > high) return false;
  if (!query) return true;
  if (question.prompt.toLowerCase().includes(query)) return true;
  if (question.note?.toLowerCase().includes(query)) return true;
  return question.answers.some((answer) => answer.toLowerCase().includes(query));
}

function byCard(a: Question, b: Question): number {
  const category = (CATEGORY_ORDER.get(a.category) ?? 0) - (CATEGORY_ORDER.get(b.category) ?? 0);
  if (category !== 0) return category;
  if (a.category === "Maps" && b.category === "Maps") {
    const topic =
      (TOPIC_ORDER.get(a.topic as MapTopic) ?? 0) - (TOPIC_ORDER.get(b.topic as MapTopic) ?? 0);
    if (topic !== 0) return topic;
  }
  if (a.difficulty !== b.difficulty) return a.difficulty - b.difficulty;
  return a.prompt.localeCompare(b.prompt, "en");
}

/** Questions in subject order, easiest first, matching the review filters. */
export function filterQuestions(questions: Question[], filters: BrowseFilters): Question[] {
  const query = filters.query.trim().toLowerCase();
  const { low, high } = difficultyBounds(filters.minDifficulty, filters.maxDifficulty);
  return questions
    .filter((question) => matches(question, filters, query, low, high))
    .sort(byCard);
}

/** How many questions each subject has under the search and difficulty, ignoring the subject chip. */
export function categoryCounts(
  questions: Question[],
  filters: Pick<BrowseFilters, "query" | "minDifficulty" | "maxDifficulty">,
): Record<Category, number> {
  const counts = Object.fromEntries(CATEGORIES.map((category) => [category, 0])) as Record<
    Category,
    number
  >;
  const query = filters.query.trim().toLowerCase();
  const { low, high } = difficultyBounds(filters.minDifficulty, filters.maxDifficulty);
  const prepared: BrowseFilters = { ...filters, category: "all", topic: "all" };
  for (const question of questions) {
    if (matches(question, prepared, query, low, high)) counts[question.category] += 1;
  }
  return counts;
}

export function topicCounts(
  questions: Question[],
  filters: Pick<BrowseFilters, "query" | "minDifficulty" | "maxDifficulty">,
): Record<MapTopic, number> {
  const counts = Object.fromEntries(MAP_TOPICS.map((topic) => [topic, 0])) as Record<MapTopic, number>;
  const query = filters.query.trim().toLowerCase();
  const { low, high } = difficultyBounds(filters.minDifficulty, filters.maxDifficulty);
  const prepared: BrowseFilters = { ...filters, category: "Maps", topic: "all" };
  for (const question of questions) {
    if (question.topic && matches(question, prepared, query, low, high)) {
      counts[question.topic] += 1;
    }
  }
  return counts;
}

const CSV_COLUMNS = [
  "id",
  "category",
  "topic",
  "difficulty",
  "kind",
  "subtype",
  "prompt",
  "answers",
  "note",
  "family",
  "surname",
  "image",
] as const;

function csvCell(value: string): string {
  if (/[",\r\n]/.test(value)) return `"${value.replace(/"/g, '""')}"`;
  return value;
}

export function questionsToCsv(questions: Question[]): string {
  const lines = [CSV_COLUMNS.join(",")];
  for (const question of questions) {
    const row = [
      question.id,
      question.category,
      question.topic ?? "",
      String(question.difficulty),
      question.kind,
      question.subtype ?? "",
      question.prompt,
      question.answers.join(" | "),
      question.note ?? "",
      question.family ?? "",
      question.surname === undefined ? "" : String(question.surname),
      question.image ?? "",
    ];
    lines.push(row.map(csvCell).join(","));
  }
  return `${lines.join("\n")}\n`;
}

export function questionsToJson(questions: Question[]): string {
  return `${JSON.stringify(questions)}\n`;
}

function slug(value: string): string {
  return value
    .toLowerCase()
    .replace(/&/g, " and ")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");
}

export function exportBasename(filters: BrowseFilters): string {
  const { low, high } = difficultyBounds(filters.minDifficulty, filters.maxDifficulty);
  const parts = ["the-snug", filters.category === "all" ? "all" : slug(filters.category)];
  if (filters.query.trim()) parts.push("search");
  if (low !== 1 || high !== MAX_DIFFICULTY) parts.push(`d${low}-${high}`);
  if (filters.topic !== "all") parts.push(slug(filters.topic));
  return parts.join("-");
}
