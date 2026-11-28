export const CATEGORIES = [
  "Geography",
  "History",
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
  "General Knowledge",
  "Maps",
] as const;

export type Category = (typeof CATEGORIES)[number];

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
