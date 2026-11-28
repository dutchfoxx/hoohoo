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
  "Linguistics",
  "Mythology",
  "Technology",
  "Mathematics",
  "Miscellaneous",
] as const;

export const IMAGE_TOPICS = ["People", "Landmarks", "Flags", "Art pieces", "Languages"] as const;

export const MAP_TOPICS = ["Countries", "Outlines", "Capitals", "Rivers", "Lakes"] as const;

export const CATEGORIES = [...GENERAL_CATEGORIES, "Images", "Maps"] as const;

export type GeneralCategory = (typeof GENERAL_CATEGORIES)[number];
export type ImageTopic = (typeof IMAGE_TOPICS)[number];
export type MapTopic = (typeof MAP_TOPICS)[number];
export type Category = (typeof CATEGORIES)[number];
export type PictureTopic = ImageTopic | MapTopic;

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
  /** Images or Maps subsection. */
  topic?: PictureTopic;
  /** When false, a bare surname does not pass. Default true for names. */
  surname?: boolean;
  /** Public path or remote URL for a picture clue. */
  image?: string;
  imageAlt?: string;
  imageCredit?: string;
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
