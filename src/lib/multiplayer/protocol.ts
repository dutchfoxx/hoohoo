export type RoomPhase = "lobby" | "question" | "reveal" | "leaderboard" | "results";

export type ClientQuestion = {
  index: number;
  total: number;
  category: string;
  topic?: string;
  difficulty: number;
  stake: number;
  penalty: number;
  prompt: string;
  image?: string;
  imageAlt?: string;
  audio?: string;
  choicesShuffled: string[];
  /** Present when the card has two lock-ins (art piece + artist). */
  fields?: {
    key: string;
    label: string;
    icon?: "frame" | "artist";
    choicesShuffled: string[];
  }[];
  timerEndsAt: number | null;
  /** Seconds on the clock; guests start this after the first audio playthrough. */
  timerSeconds?: number;
};

export type PublicPlayer = {
  name: string;
  locked: boolean;
  score: number;
  rank: number;
  face?: string;
};

export type PlayerResult = {
  id: string;
  name: string;
  input: string;
  status: "correct" | "close" | "wrong" | "passed" | "timed";
  mode: "type" | "choice" | "pin";
  delta: number;
  score: number;
  rank: number;
};

export type Standing = {
  id: string;
  name: string;
  score: number;
  rank: number;
  previousRank?: number;
  streak: number;
  typedPoints: number;
};

export type WireMessage =
  | { type: "JOIN"; playerId?: string; playerName: string; playerToken?: string; playerFace?: string; joinKey?: string }
  | { type: "STATE_SYNC"; phase: RoomPhase; players: PublicPlayer[]; question?: ClientQuestion; reveal?: RevealPayload; standings?: Standing[]; hostPlays: boolean; roundIndex: number; roundTotal: number }
  | { type: "QUESTION_START"; question: ClientQuestion }
  | { type: "SUBMIT_ANSWER"; playerId: string; playerToken: string; input: string; mode: "type" | "choice" | "pin" }
  | { type: "PLAYER_LOCKED"; playerId: string }
  | { type: "QUESTION_REVEAL"; answer: string; note?: string; results: PlayerResult[]; standings: Standing[] }
  | { type: "SHOW_LEADERBOARD" }
  | { type: "ROUND_OVER"; standings: Standing[] }
  | { type: "KICK"; playerName: string }
  | { type: "CLOSE_ROUND" }
  | { type: "TABLE_CLOSED" }
  | { type: "RESET_LOBBY" }
  | { type: "HOST_PLAYS"; on: boolean };

export type RevealPayload = {
  answer: string;
  note?: string;
  results: PlayerResult[];
};

export type TableSync = Extract<WireMessage, { type: "STATE_SYNC" }>;

/** Drop names, photos, and typed answers for listeners who are not at the table. */
export function redactTableIdentities(message: TableSync): TableSync {
  return {
    ...message,
    players: message.players.map((player) => ({
      name: "Player",
      locked: player.locked,
      score: player.score,
      rank: player.rank,
    })),
    standings: message.standings?.map((row) => ({ ...row, name: "Player" })),
    reveal: message.reveal
      ? {
          ...message.reveal,
          results: message.reveal.results.map((row) => ({ ...row, name: "Player", input: "" })),
        }
      : undefined,
  };
}

export const ROOM_CODE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ";

export function randomRoomCode(): string {
  let code = "";
  for (let index = 0; index < 4; index++) {
    code += ROOM_CODE_ALPHABET[Math.floor(Math.random() * ROOM_CODE_ALPHABET.length)]!;
  }
  return code;
}

export function normalizeRoomCode(raw: string): string | null {
  const code = raw.replace(/[^a-zA-Z]/g, "").toUpperCase().slice(0, 4);
  return code.length === 4 ? code : null;
}

export function randomId(): string {
  return crypto.randomUUID();
}

export const FACE_DATA_PREFIX = "data:image/jpeg;base64,";
export const FACE_MAX_CHARS = 48_000;

/** Same-origin quiz assets only — no remote, data, or javascript URLs. */
export function sanitizeMediaSrc(raw: unknown, kind: "image" | "audio"): string | undefined {
  if (typeof raw !== "string") return undefined;
  const value = raw.trim();
  if (!value.startsWith("/") || value.startsWith("//")) return undefined;
  if (value.includes("\\") || value.includes("..") || value.includes(":") || value.includes("?") || value.includes("#")) {
    return undefined;
  }
  if (/\s/.test(value)) return undefined;
  if (kind === "audio" && !value.startsWith("/audio/")) return undefined;
  if (kind === "image" && !value.startsWith("/images/") && !value.startsWith("/maps/")) return undefined;
  if (!/\.[a-zA-Z0-9]{2,5}$/.test(value)) return undefined;
  return value;
}

export function sanitizeClientQuestion(raw: ClientQuestion | undefined): ClientQuestion | undefined {
  if (!raw) return undefined;
  const image = sanitizeMediaSrc(raw.image, "image");
  const audio = sanitizeMediaSrc(raw.audio, "audio");
  const imageAlt =
    typeof raw.imageAlt === "string" ? raw.imageAlt.replace(/[<>]/g, "").trim().slice(0, 160) : undefined;
  return {
    ...raw,
    image,
    audio,
    imageAlt: imageAlt || undefined,
  };
}

export function sanitizeFace(raw: unknown): string | null {
  if (typeof raw !== "string") return null;
  if (!raw.startsWith(FACE_DATA_PREFIX)) return null;
  if (raw.length > FACE_MAX_CHARS) return null;
  const payload = raw.slice(FACE_DATA_PREFIX.length);
  if (payload.length < 32) return null;
  if (!/^[A-Za-z0-9+/]+={0,2}$/.test(payload)) return null;
  return raw;
}
