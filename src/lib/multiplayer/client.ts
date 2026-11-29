import { HOST_SECRET_HEADER } from "./host-secret.ts";
import type { ClientQuestion, PlayerResult, RoomPhase, Standing, WireMessage } from "./protocol.ts";
import { normalizeRoomCode } from "./protocol.ts";

export type Table = {
  code: string;
  hostSecret: string;
  joinKey: string;
  joinUrl: string;
};

function friendlyApiError(response: Response, error?: string): string {
  if (error) return error;
  if (response.status === 401) return "Could not reach the table.";
  return "The table did not answer.";
}

async function readJson<T>(response: Response): Promise<T> {
  const body = (await response.json().catch(() => ({}))) as T & { error?: string };
  if (!response.ok) {
    throw new Error(friendlyApiError(response, body.error));
  }
  return body;
}

export async function openTable(): Promise<Table> {
  const response = await fetch("/api/room", {
    method: "POST",
    cache: "no-store",
    credentials: "same-origin",
  });
  const data = await readJson<{ code: string; hostSecret: string; joinKey: string }>(response);
  const code = normalizeRoomCode(data.code);
  if (!code || !data.hostSecret || !data.joinKey) throw new Error("Could not open a table.");
  return {
    code,
    hostSecret: data.hostSecret,
    joinKey: data.joinKey,
    joinUrl: `${window.location.origin}/join/${code}?k=${encodeURIComponent(data.joinKey)}`,
  };
}

export async function postRoom(
  code: string,
  body: WireMessage & {
    hostSecret?: string;
    joinKey?: string;
    playerId?: string;
    playerToken?: string;
    playerName?: string;
    playerFace?: string;
    question?: ClientQuestion;
    standings?: Standing[];
    answer?: string;
    note?: string;
    results?: unknown;
    on?: boolean;
    input?: string;
    mode?: "type" | "choice" | "pin";
  },
) {
  const response = await fetch(`/api/room/${code}`, {
    method: "POST",
    cache: "no-store",
    credentials: "same-origin",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  return readJson<{ ok?: boolean; playerId?: string; playerName?: string; playerToken?: string }>(response);
}

export async function fetchAnswers(code: string, hostSecret: string) {
  const response = await fetch(`/api/room/${code}?answers=1`, {
    cache: "no-store",
    credentials: "same-origin",
    headers: { [HOST_SECRET_HEADER]: hostSecret },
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

export function listenRoom(
  code: string,
  onMessage: (message: WireMessage) => void,
  joinKey?: string,
): () => void {
  const invite = joinKey ? `&k=${encodeURIComponent(joinKey)}` : "";
  const source = new EventSource(
    `/api/room/${encodeURIComponent(code)}/events?c=${crypto.randomUUID()}${invite}`,
    { withCredentials: true },
  );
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
