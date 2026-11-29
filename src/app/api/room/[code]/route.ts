import { connection, NextResponse } from "next/server";
import { readHostSecret } from "@/lib/multiplayer/host-secret";
import { resolveViewerKey } from "@/lib/multiplayer/identity-gate";
import { playerCookieName, serializeAuthCookie } from "@/lib/multiplayer/table-cookies";
import { allowJoin, allowRoomPost, allowRoomProbe, MAX_PLAYERS_PER_ROOM } from "@/lib/multiplayer/limits";
import { declaredBodyTooLarge, readLimitedJson, tooLargeResponse } from "@/lib/multiplayer/read-body";
import { secretsMatch } from "@/lib/multiplayer/secrets";
import {
  closeRoom,
  finishRound,
  getRoom,
  joinRoom,
  kickPlayer,
  playerAnswers,
  resetLobby,
  revealQuestion,
  setHostPlays,
  showLeaderboard,
  startQuestion,
  submitAnswer,
} from "@/lib/multiplayer/hub";
import { normalizeRoomCode, type WireMessage } from "@/lib/multiplayer/protocol";

type Body = WireMessage & { hostSecret?: string; playerToken?: string; joinKey?: string };

function missingTable(): Response {
  return Response.json({ error: "No table with that code." }, { status: 404 });
}

export async function GET(
  request: Request,
  { params }: { params: Promise<{ code: string }> },
) {
  const viewer = await resolveViewerKey(request);
  if (viewer instanceof Response) return viewer;
  if (!allowRoomProbe(viewer)) {
    return Response.json({ error: "Slow down — try again in a moment." }, { status: 429 });
  }
  await connection();
  const url = new URL(request.url);
  if (url.searchParams.get("answers") !== "1") {
    return Response.json({ error: "Not found." }, { status: 404 });
  }
  const { code: raw } = await params;
  const code = normalizeRoomCode(raw);
  const secret = readHostSecret(request);
  if (!code || !secret) return Response.json({ error: "Host only." }, { status: 403 });
  const room = await getRoom(code);
  if (!room || secret !== room.hostSecret) {
    return Response.json({ error: "Host only." }, { status: 403 });
  }
  return Response.json({
    phase: room.phase,
    answers: await playerAnswers(code),
    results: room.reveal?.results,
    standings: room.standings,
  });
}

export async function POST(
  request: Request,
  { params }: { params: Promise<{ code: string }> },
) {
  const viewer = await resolveViewerKey(request);
  if (viewer instanceof Response) return viewer;
  if (declaredBodyTooLarge(request)) return tooLargeResponse();
  if (!allowRoomPost(viewer)) {
    return Response.json({ error: "Slow down — try again in a moment." }, { status: 429 });
  }
  const body = await readLimitedJson<Body>(request);
  if (body instanceof Response) return body;
  await connection();
  const { code: raw } = await params;
  const code = normalizeRoomCode(raw);
  if (!code) return missingTable();
  const room = await getRoom(code);

  switch (body.type) {
    case "JOIN": {
      if (!allowJoin(viewer)) {
        return Response.json({ error: "Slow down — try again in a moment." }, { status: 429 });
      }
      if (!room || !secretsMatch(body.joinKey, room.joinKey)) return missingTable();
      if (room.players.length >= MAX_PLAYERS_PER_ROOM) {
        return Response.json({ error: "This table is full." }, { status: 429 });
      }
      const joined = await joinRoom(
        code,
        body.playerName,
        body.playerId,
        body.playerToken,
        body.playerFace,
      );
      if (!joined) return Response.json({ error: "Need a pub name." }, { status: 400 });
      const joinedResponse = NextResponse.json({
        playerId: joined.player.id,
        playerName: joined.player.name,
        playerToken: joined.sessionToken,
      });
      joinedResponse.headers.append(
        "Set-Cookie",
        serializeAuthCookie(request, playerCookieName(code), joined.sessionToken),
      );
      return joinedResponse;
    }
    case "KICK": {
      if (!body.hostSecret || !(await kickPlayer(code, body.hostSecret, body.playerName))) {
        return Response.json({ error: "Host only." }, { status: 403 });
      }
      return Response.json({ ok: true });
    }
    case "HOST_PLAYS": {
      if (!body.hostSecret || !(await setHostPlays(code, body.hostSecret, body.on))) {
        return Response.json({ error: "Host only." }, { status: 403 });
      }
      return Response.json({ ok: true });
    }
    case "QUESTION_START": {
      if (!body.hostSecret || !(await startQuestion(code, body.hostSecret, body.question))) {
        return Response.json({ error: "Host only." }, { status: 403 });
      }
      return Response.json({ ok: true });
    }
    case "SUBMIT_ANSWER": {
      if (
        !body.playerToken ||
        !(await submitAnswer(code, body.playerId, body.playerToken, body.input, body.mode))
      ) {
        return Response.json({ error: "Cannot lock that in." }, { status: 400 });
      }
      return Response.json({ ok: true });
    }
    case "QUESTION_REVEAL": {
      if (
        !body.hostSecret ||
        !(await revealQuestion(
          code,
          body.hostSecret,
          { answer: body.answer, note: body.note, results: body.results },
          body.standings,
        ))
      ) {
        return Response.json({ error: "Host only." }, { status: 403 });
      }
      return Response.json({ ok: true });
    }
    case "SHOW_LEADERBOARD": {
      if (!body.hostSecret || !(await showLeaderboard(code, body.hostSecret))) {
        return Response.json({ error: "Host only." }, { status: 403 });
      }
      return Response.json({ ok: true });
    }
    case "ROUND_OVER": {
      if (!body.hostSecret || !(await finishRound(code, body.hostSecret, body.standings))) {
        return Response.json({ error: "Host only." }, { status: 403 });
      }
      return Response.json({ ok: true });
    }
    case "RESET_LOBBY": {
      if (!body.hostSecret || !(await resetLobby(code, body.hostSecret))) {
        return Response.json({ error: "Host only." }, { status: 403 });
      }
      return Response.json({ ok: true });
    }
    case "CLOSE_ROUND": {
      if (!body.hostSecret || !(await closeRoom(code, body.hostSecret))) {
        return Response.json({ error: "Host only." }, { status: 403 });
      }
      return Response.json({ ok: true });
    }
    default:
      return Response.json({ error: "Unknown message." }, { status: 400 });
  }
}