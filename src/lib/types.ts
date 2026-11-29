export const GENERAL_CATEGORIES = [
  "Geography",
  "History & Treaties",
  "Politics",
  "Science & Astronomy",
  "Medicine",
  "Nature",
  "Mathematics",
  "Technology",
  "Literature",
  "Linguistics",
  "Art",
  "Music",
  "Film & Television",
  "Sports",
  "Gaming",
  "Food & Drink",
  "Mythology",
  "Miscellaneous",
] as const;

export const IMAGE_TOPICS = [
  "People",
  "Landmarks",
  "Animals",
  "Flags",
  "Art pieces",
  "Brands",
  "Languages",
] as const;

export const MAP_TOPICS = [
  "Countries",
  "Outlines",
  "Capitals",
  "Rivers & Lakes",
  "Geographic features",
  "Pin the country",
  "Pin the capital",
] as const;

export const AUDIO_TOPICS = ["Languages"] as const;

export const CATEGORIES = [...GENERAL_CATEGORIES, "Images", "Maps", "Audio"] as const;

export type GeneralCategory = (typeof GENERAL_CATEGORIES)[number];
export type ImageTopic = (typeof IMAGE_TOPICS)[number];
export type MapTopic = (typeof MAP_TOPICS)[number];
export type AudioTopic = (typeof AUDIO_TOPICS)[number];
export type Category = (typeof CATEGORIES)[number];
export type PictureTopic = ImageTopic | MapTopic | AudioTopic;

export const MAX_DIFFICULTY = 5;

export type AnswerKind =
  | "text"
  | "name"
  | "place"
  | "year"
  | "number"
  | "formula"
  | "short";

export type AnswerFieldIcon = "frame" | "artist";

/** Extra typed/choice fields on a card (artist on Art pieces; later, composer on music). */
export type AnswerField = {
  key: string;
  label: string;
  icon?: AnswerFieldIcon;
  answers: string[];
  choices: string[];
  kind?: AnswerKind;
  surname?: boolean;
};

export type Question = {
  id: string;
  category: Category;
  difficulty: number;
  prompt: string;
  answers: string[];
  /** Four options for multiple-choice: the canonical answer plus three same-kind foils. */
  choices: string[];
  /** Extra fields after the primary answers — Art pieces add the artist. */
  fields?: AnswerField[];
  kind: AnswerKind;
  note?: string;
  family?: string;
  /** Question shape, such as an ISO code or an atomic number. A round spends each shape once before repeating it. */
  subtype?: string;
  /** Images, Maps, or Audio subsection. */
  topic?: PictureTopic;
  /** When false, a bare surname does not pass. Default true for names. */
  surname?: boolean;
  /** Public path or remote URL for a picture clue. */
  image?: string;
  /** Public path for a spoken clue. */
  audio?: string;
  imageAlt?: string;
  imageCredit?: string;
  /** ISO A3 code of the country to tap, for Maps › Pin the country. */
  pinTarget?: string;
  /** Cap for distance scoring (Pin the capital is 100). */
  pinMax?: number;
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
