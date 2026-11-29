import { sql } from "../db.ts";
import { MAX_ACTIVE_ROOMS_PER_VIEWER, MAX_PLAYERS_PER_ROOM } from "./limits.ts";
import {
  type ClientQuestion,
  type PublicPlayer,
  type RevealPayload,
  type RoomPhase,
  type Standing,
  type WireMessage,
  normalizeRoomCode,
  randomId,
  randomRoomCode,
  sanitizeClientQuestion,
  sanitizeFace,
} from "./protocol.ts";

export type HubPlayer = {
  id: string;
  name: string;
  locked: boolean;
  score: number;
  streak: number;
  typedPoints: number;
  input: string;
  mode: "type" | "choice" | "pin";
  face?: string;
};

export type RoomRecord = {
  code: string;
  hostSecret: string;
  joinKey: string;
  hostPlays: boolean;
  phase: RoomPhase;
  question?: ClientQuestion;
  reveal?: RevealPayload;
  standings: Standing[];
  roundIndex: number;
  roundTotal: number;
  players: HubPlayer[];
};

type RoomRow = {
  code: string;
  host_secret: string;
  join_key: string | null;
  host_plays: boolean | string | number;
  phase: string;
  question: unknown;
  reveal: unknown;
  standings: unknown;
  round_index: number | string;
  round_total: number | string;
};

type PlayerRow = {
  id: string;
  name: string;
  session_token: string | null;
  locked: boolean | string | number;
  score: number | string;
  streak: number | string;
  typed_points: number | string;
  input: string;
  mode: string;
  face: string | null;
};

function asBool(value: boolean | string | number): boolean {
  return value === true || value === "t" || value === "true" || value === 1 || value === "1";
}

function asJson<T>(value: unknown, fallback: T): T {
  if (value == null) return fallback;
  if (typeof value === "string") {
    try {
      return JSON.parse(value) as T;
    } catch {
      return fallback;
    }
  }
  return value as T;
}

function ranks(players: HubPlayer[]): PublicPlayer[] {
  const ordered = [...players].sort((a, b) => b.score - a.score || a.name.localeCompare(b.name));
  return ordered.map((player, index) => ({
    name: player.name,
    locked: player.locked,
    score: player.score,
    rank: index + 1,
    ...(player.face ? { face: player.face } : {}),
  }));
}

function mapPlayer(row: PlayerRow): HubPlayer {
  const mode = row.mode === "choice" || row.mode === "pin" ? row.mode : "type";
  const face = sanitizeFace(row.face) ?? undefined;
  return {
    id: row.id,
    name: row.name,
    locked: asBool(row.locked),
    score: Number(row.score) || 0,
    streak: Number(row.streak) || 0,
    typedPoints: Number(row.typed_points) || 0,
    input: row.input ?? "",
    mode,
    ...(face ? { face } : {}),
  };
}

function mapRoom(row: RoomRow, players: HubPlayer[]): RoomRecord {
  const phase = (["lobby", "question", "reveal", "leaderboard", "results"] as const).includes(row.phase as RoomPhase)
    ? (row.phase as RoomPhase)
    : "lobby";
  return {
    code: row.code,
    hostSecret: row.host_secret,
    joinKey: row.join_key?.trim() ?? "",
    hostPlays: asBool(row.host_plays),
    phase,
    question: asJson<ClientQuestion | undefined>(row.question, undefined),
    reveal: asJson<RevealPayload | undefined>(row.reveal, undefined),
    standings: asJson<Standing[]>(row.standings, []),
    roundIndex: Number(row.round_index) || 0,
    roundTotal: Number(row.round_total) || 0,
    players,
  };
}

export function snapshot(room: RoomRecord): Extract<WireMessage, { type: "STATE_SYNC" }> {
  return {
    type: "STATE_SYNC",
    phase: room.phase,
    players: ranks(room.players),
    question: sanitizeClientQuestion(room.question),
    reveal: room.reveal,
    standings: room.standings,
    hostPlays: room.hostPlays,
    roundIndex: room.roundIndex,
    roundTotal: room.roundTotal,
  };
}

export async function roomHasPlayerToken(code: string, token: string): Promise<boolean> {
  const normalized = normalizeRoomCode(code);
  const session = token.trim();
  if (!normalized || !session) return false;
  const rows = await sql<{ ok: number }>(
    "select 1 as ok from players where code = $1 and session_token = $2 limit 1",
    [normalized, session],
  );
  return Boolean(rows[0]);
}

export async function getRoom(code: string): Promise<RoomRecord | undefined> {
  const normalized = normalizeRoomCode(code);
  if (!normalized) return undefined;
  const rooms = await sql<RoomRow>("select * from rooms where code = $1", [normalized]);
  const row = rooms[0];
  if (!row) return undefined;
  const players = await sql<PlayerRow>(
    "select id, name, session_token, locked, score, streak, typed_points, input, mode, face from players where code = $1",
    [normalized],
  );
  return mapRoom(row, players.map(mapPlayer));
}

export async function createRoom(
  hostViewer: string,
): Promise<{ code: string; hostSecret: string; joinKey: string }> {
  await sql("delete from rooms where created_at < now() - interval '12 hours'");
  const [{ count }] = await sql<{ count: string }>(
    `select count(*)::text as count from rooms
     where host_viewer = $1 and created_at > now() - interval '12 hours'`,
    [hostViewer],
  );
  if (Number(count) >= MAX_ACTIVE_ROOMS_PER_VIEWER) {
    throw new Error("too_many_tables");
  }
  for (let attempt = 0; attempt < 12; attempt++) {
    const code = randomRoomCode();
    const hostSecret = randomId();
    const joinKey = randomId();
    try {
      await sql(
        "insert into rooms (code, host_secret, phase, host_plays, host_viewer, join_key) values ($1, $2, 'lobby', true, $3, $4)",
        [code, hostSecret, hostViewer, joinKey],
      );
      return { code, hostSecret, joinKey };
    } catch {
      /* code collision */
    }
  }
  throw new Error("Could not open a table.");
}

async function playerTokenFor(id: string, code: string): Promise<string | null> {
  const rows = await sql<{ session_token: string | null }>(
    "select session_token from players where id = $1 and code = $2",
    [id, code],
  );
  return rows[0]?.session_token ?? null;
}

export async function joinRoom(
  code: string,
  playerName: string,
  playerId?: string,
  playerToken?: string,
  playerFace?: string,
): Promise<{ player: HubPlayer; sessionToken: string } | null> {
  const room = await getRoom(code);
  if (!room) return null;
  const name = playerName.trim().slice(0, 14);
  if (!name) return null;
  if (room.players.length >= MAX_PLAYERS_PER_ROOM) return null;
  const face = sanitizeFace(playerFace) ?? undefined;
  if (playerId) {
    const existing = room.players.find((player) => player.id === playerId);
    if (!existing) return null;
    const token = await playerTokenFor(playerId, room.code);
    if (!token || token !== playerToken?.trim()) return null;
    if (face) {
      await sql("update players set name = $1, face = $2 where id = $3 and code = $4", [
        name,
        face,
        playerId,
        room.code,
      ]);
      return {
        player: { ...existing, name, face },
        sessionToken: token,
      };
    }
    await sql("update players set name = $1 where id = $2 and code = $3", [name, playerId, room.code]);
    return {
      player: { ...existing, name },
      sessionToken: token,
    };
  }
  const id = randomId();
  const sessionToken = randomId();
  await sql(
    "insert into players (id, code, name, session_token, face) values ($1, $2, $3, $4, $5)",
    [id, room.code, name, sessionToken, face ?? null],
  );
  return {
    player: {
      id,
      name,
      locked: false,
      score: 0,
      streak: 0,
      typedPoints: 0,
      input: "",
      mode: "type",
      ...(face ? { face } : {}),
    },
    sessionToken,
  };
}

export async function kickPlayer(code: string, hostSecret: string, playerName: string): Promise<boolean> {
  const room = await getRoom(code);
  if (!room || room.hostSecret !== hostSecret) return false;
  const name = playerName.trim().slice(0, 14);
  if (!name) return false;
  await sql("delete from players where code = $1 and name = $2", [room.code, name]);
  return true;
}

export async function setHostPlays(code: string, hostSecret: string, on: boolean): Promise<boolean> {
  const room = await getRoom(code);
  if (!room || room.hostSecret !== hostSecret) return false;
  await sql("update rooms set host_plays = $1, updated_at = now() where code = $2", [on, room.code]);
  return true;
}

export async function startQuestion(
  code: string,
  hostSecret: string,
  question: ClientQuestion,
): Promise<boolean> {
  const room = await getRoom(code);
  const safe = sanitizeClientQuestion(question);
  if (!room || room.hostSecret !== hostSecret || !safe) return false;
  await sql(
    `update rooms set phase = 'question', question = $1::jsonb, reveal = null,
      round_index = $2, round_total = $3, updated_at = now() where code = $4`,
    [JSON.stringify(safe), safe.index, safe.total, room.code],
  );
  await sql(
    "update players set locked = false, input = '', mode = 'type' where code = $1",
    [room.code],
  );
  return true;
}

export async function submitAnswer(
  code: string,
  playerId: string,
  playerToken: string,
  input: string,
  mode: "type" | "choice" | "pin",
): Promise<boolean> {
  const room = await getRoom(code);
  if (!room || room.phase !== "question") return false;
  const player = room.players.find((item) => item.id === playerId);
  if (!player || player.locked) return false;
  const token = await playerTokenFor(playerId, room.code);
  if (!token || token !== playerToken.trim()) return false;
  const safeMode = mode === "choice" || mode === "pin" ? mode : "type";
  const updated = await sql<{ id: string }>(
    "update players set input = $1, mode = $2, locked = true where id = $3 and code = $4 and locked = false and session_token = $5 returning id",
    [input.slice(0, 800), safeMode, playerId, room.code, token],
  );
  return updated.length > 0;
}

export async function revealQuestion(
  code: string,
  hostSecret: string,
  payload: RevealPayload,
  standings: Standing[],
): Promise<boolean> {
  const room = await getRoom(code);
  if (!room || room.hostSecret !== hostSecret) return false;
  if (room.phase === "reveal") return true;
  await sql(
    `update rooms set phase = 'reveal', reveal = $1::jsonb, standings = $2::jsonb, updated_at = now()
     where code = $3`,
    [JSON.stringify(payload), JSON.stringify(standings), room.code],
  );
  for (const result of payload.results) {
    const standing = standings.find((item) => item.id === result.id);
    await sql(
      "update players set score = $1, streak = $2, typed_points = $3, locked = true where id = $4 and code = $5",
      [result.score, standing?.streak ?? 0, standing?.typedPoints ?? 0, result.id, room.code],
    );
  }
  return true;
}

export async function showLeaderboard(code: string, hostSecret: string): Promise<boolean> {
  const room = await getRoom(code);
  if (!room || room.hostSecret !== hostSecret) return false;
  if (room.phase !== "reveal" && room.phase !== "leaderboard") return false;
  await sql("update rooms set phase = 'leaderboard', updated_at = now() where code = $1", [room.code]);
  return true;
}

export async function finishRound(code: string, hostSecret: string, standings: Standing[]): Promise<boolean> {
  const room = await getRoom(code);
  if (!room || room.hostSecret !== hostSecret) return false;
  await sql(
    `update rooms set phase = 'results', question = null, reveal = null, standings = $1::jsonb,
      updated_at = now() where code = $2`,
    [JSON.stringify(standings), room.code],
  );
  return true;
}

export async function resetLobby(code: string, hostSecret: string): Promise<boolean> {
  const room = await getRoom(code);
  if (!room || room.hostSecret !== hostSecret) return false;
  await sql(
    `update rooms set phase = 'lobby', question = null, reveal = null, standings = '[]'::jsonb,
      round_index = 0, round_total = 0, updated_at = now() where code = $1`,
    [room.code],
  );
  await sql(
    `update players set locked = false, input = '', score = 0, streak = 0, typed_points = 0, mode = 'type'
     where code = $1`,
    [room.code],
  );
  return true;
}

export async function closeRoom(code: string, hostSecret: string): Promise<boolean> {
  const room = await getRoom(code);
  if (!room || room.hostSecret !== hostSecret) return false;
  await sql("delete from rooms where code = $1", [room.code]);
  return true;
}

export async function playerAnswers(
  code: string,
): Promise<
  { id: string; name: string; input: string; mode: HubPlayer["mode"]; score: number; streak: number; typedPoints: number }[]
> {
  const room = await getRoom(code);
  if (!room) return [];
  return room.players.map((player) => ({
    id: player.id,
    name: player.name,
    input: player.input,
    mode: player.mode,
    score: player.score,
    streak: player.streak,
    typedPoints: player.typedPoints,
  }));
}
