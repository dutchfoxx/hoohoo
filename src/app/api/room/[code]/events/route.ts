import { connection } from "next/server";
import { resolveViewerKey } from "@/lib/multiplayer/identity-gate";
import { readHostSecret } from "@/lib/multiplayer/host-secret";
import { getRoom, roomHasPlayerToken, snapshot } from "@/lib/multiplayer/hub";
import { allowRoomProbe, MAX_SSE_MS } from "@/lib/multiplayer/limits";
import { normalizeRoomCode, redactTableIdentities } from "@/lib/multiplayer/protocol";
import { secretsMatch } from "@/lib/multiplayer/secrets";
import { releaseEventStream, tryAcquireEventStream } from "@/lib/multiplayer/sse-limit";
import { hostCookieName, playerCookieName, readCookie } from "@/lib/multiplayer/table-cookies";

const POLL_MS = 1500;

export async function GET(
  request: Request,
  { params }: { params: Promise<{ code: string }> },
) {
  const viewer = await resolveViewerKey(request);
  if (viewer instanceof Response) return viewer;
  if (!allowRoomProbe(viewer)) {
    return new Response("Slow down — try again in a moment.", { status: 429 });
  }
  await connection();

  const { code: raw } = await params;
  const code = normalizeRoomCode(raw);
  const secret = code ? readHostSecret(request) || readCookie(request, hostCookieName(code)) : "";
  const token = code ? (readCookie(request, playerCookieName(code)) ?? "") : "";
  const joinKey = new URL(request.url).searchParams.get("k")?.trim() ?? "";
  if (!code || (!secret && !token && !joinKey)) {
    return new Response("No table with that code.", { status: 404 });
  }
  const room = await getRoom(code);
  if (!room) {
    return new Response("No table with that code.", { status: 404 });
  }

  const identities =
    Boolean(secret && secret === room.hostSecret) || (token ? await roomHasPlayerToken(code, token) : false);
  if (!identities && !secretsMatch(joinKey, room.joinKey)) {
    return new Response("No table with that code.", { status: 404 });
  }
  if (!tryAcquireEventStream(viewer, code)) {
    return new Response("Too many listeners at this table.", { status: 503 });
  }

  const encoder = new TextEncoder();
  const pad = `: ${" ".repeat(512)}\n`;
  let last = "";
  let released = false;
  let ticking = false;
  let cleanup = () => {};
  const started = Date.now();

  const stream = new ReadableStream({
    start(controller) {
      const send = (chunk: string) => {
        if (released) return;
        try {
          controller.enqueue(encoder.encode(chunk));
        } catch {
          cleanup();
        }
      };
      const close = () => {
        cleanup();
        try {
          controller.close();
        } catch {
          /* already closed */
        }
      };
      const tick = async () => {
        if (released || ticking || request.signal.aborted) return;
        if (Date.now() - started > MAX_SSE_MS) {
          close();
          return;
        }
        ticking = true;
        try {
          const current = await getRoom(code);
          if (!current) {
            send(`${pad}data: ${JSON.stringify({ type: "TABLE_CLOSED" })}\n\n`);
            close();
            return;
          }
          const payload = identities ? snapshot(current) : redactTableIdentities(snapshot(current));
          const json = JSON.stringify(payload);
          if (json !== last) {
            last = json;
            send(`${pad}data: ${json}\n\n`);
          }
        } catch {
          /* keep the telly listening */
        } finally {
          ticking = false;
        }
      };
      const poll = setInterval(() => {
        void tick();
      }, POLL_MS);
      cleanup = () => {
        if (released) return;
        released = true;
        clearInterval(poll);
        releaseEventStream(viewer, code);
        request.signal.removeEventListener("abort", cleanup);
      };
      request.signal.addEventListener("abort", cleanup);
      void tick();
    },
    cancel() {
      cleanup();
    },
  });

  return new Response(stream, {
    headers: {
      "Content-Type": "text/event-stream; charset=utf-8",
      "Cache-Control": "no-cache, no-transform",
      Connection: "keep-alive",
      "X-Accel-Buffering": "no",
      "Content-Encoding": "identity",
    },
  });
}
