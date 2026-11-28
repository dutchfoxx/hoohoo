export const GENERAL_CATEGORIES = [
  "Geography",
  "History",
  "Treaties",
  "Science",
  "Nature",
  "Literature",
  "Film & Television",
  "Music",
  "Art",
  "Sports",
  "Food & Drink",
  "Language",
  "Mythology",
  "Technology",
  "Mathematics",
  "Miscellaneous",
] as const;

export const MAP_TOPICS = ["Countries", "Outlines", "Capitals", "Rivers", "Lakes"] as const;

export const CATEGORIES = [...GENERAL_CATEGORIES, "Maps"] as const;

export type GeneralCategory = (typeof GENERAL_CATEGORIES)[number];
export type MapTopic = (typeof MAP_TOPICS)[number];
export type Category = (typeof CATEGORIES)[number];

export const MAX_DIFFICULTY = 5;

export type AnswerKind =
  | "text"
  | "name"
  | "place"
  | "year"
  | "number"
  | "formula"
  | "short";

export type Question = {
  id: string;
  category: Category;
  difficulty: number;
  prompt: string;
  answers: string[];
  /** Four options for multiple-choice: the canonical answer plus three same-kind foils. */
  choices: string[];
  kind: AnswerKind;
  note?: string;
  family?: string;
  /** Question shape, such as an ISO code or an atomic number. A round spends each shape once before repeating it. */
  subtype?: string;
  /** Maps subsection: countries, outlines, capitals, rivers, or lakes. */
  topic?: MapTopic;
  /** When false, a bare surname does not pass. Default true for names. */
  surname?: boolean;
  /** Public path to an illustration, used by the Maps category. */
  image?: string;
  imageAlt?: string;
};

export type MatchVia =
  | "exact"
  | "alias"
  | "typo"
  | "surname"
  | "contained"
  | "near"
  | "none";

export type MatchResult = {
  status: "correct" | "close" | "wrong";
  via: MatchVia;
  /** The accepted answer string that matched, when one did. */
  matched?: string;
  canonical: string;
};
