import type { ClientQuestion, PlayerResult, RoomPhase, Standing, WireMessage } from "./protocol.ts";
import { normalizeRoomCode } from "./protocol.ts";

export type Table = {
  code: string;
  hostSecret: string;
  joinUrl: string;
};

async function readJson<T>(response: Response): Promise<T> {
  const body = (await response.json().catch(() => ({}))) as T & { error?: string };
  if (!response.ok) {
    throw new Error(body.error || "The table did not answer.");
  }
  return body;
}

export async function openTable(): Promise<Table> {
  const response = await fetch("/api/room", { method: "POST", cache: "no-store" });
  const data = await readJson<{ code: string; hostSecret: string }>(response);
  const code = normalizeRoomCode(data.code);
  if (!code || !data.hostSecret) throw new Error("Could not open a table.");
  return {
    code,
    hostSecret: data.hostSecret,
    joinUrl: `${window.location.origin}/join/${code}`,
  };
}

export async function postRoom(code: string, body: WireMessage & { hostSecret?: string; playerId?: string; playerName?: string; question?: ClientQuestion; standings?: Standing[]; answer?: string; note?: string; results?: unknown; on?: boolean; input?: string; mode?: "type" | "choice" | "pin" }) {
  const response = await fetch(`/api/room/${code}`, {
    method: "POST",
    cache: "no-store",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return readJson<{ ok?: boolean; playerId?: string; playerName?: string }>(response);
}

export async function fetchAnswers(code: string, hostSecret: string) {
  const response = await fetch(`/api/room/${code}?answers=1&secret=${encodeURIComponent(hostSecret)}`, {
    cache: "no-store",
  });
  const data = await readJson<{
    phase?: RoomPhase;
    answers: {
      id: string;
      name: string;
      input: string;
      mode: "type" | "choice" | "pin";
      score: number;
      streak: number;
      typedPoints: number;
    }[];
    results?: PlayerResult[];
    standings?: Standing[];
  }>(response);
  return data;
}

export function listenRoom(code: string, onMessage: (message: WireMessage) => void): () => void {
  const source = new EventSource(`/api/room/${encodeURIComponent(code)}/events?c=${crypto.randomUUID()}`);
  source.onmessage = (event) => {
    try {
      onMessage(JSON.parse(event.data) as WireMessage);
    } catch {
      /* ignore malformed frames */
    }
  };
  return () => source.close();
}

export function isLivePhase(phase: RoomPhase | undefined): boolean {
  return phase === "question" || phase === "reveal" || phase === "leaderboard" || phase === "results";
}
