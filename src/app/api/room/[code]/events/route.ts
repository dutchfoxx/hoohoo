import { connection } from "next/server";
import { resolveViewerKey } from "@/lib/multiplayer/identity-gate";
import { getRoom, snapshot } from "@/lib/multiplayer/hub";
import { normalizeRoomCode } from "@/lib/multiplayer/protocol";
import { releaseEventStream, tryAcquireEventStream } from "@/lib/multiplayer/sse-limit";

const POLL_MS = 1500;

export async function GET(
  request: Request,
  { params }: { params: Promise<{ code: string }> },
) {
  const viewer = await resolveViewerKey(request);
  if (viewer instanceof Response) return viewer;
  await connection();
  if (!tryAcquireEventStream(viewer)) {
    return new Response("Too many listeners at this table.", { status: 503 });
  }

  const { code: raw } = await params;
  const code = normalizeRoomCode(raw);
  if (!code) {
    releaseEventStream(viewer);
    return new Response("No table with that code.", { status: 404 });
  }
  const room = await getRoom(code);
  if (!room) {
    releaseEventStream(viewer);
    return new Response("No table with that code.", { status: 404 });
  }

  const encoder = new TextEncoder();
  const pad = `: ${" ".repeat(512)}\n`;
  let last = "";
  let closed = false;
  let ticking = false;

  const stream = new ReadableStream({
    start(controller) {
      const send = (chunk: string) => {
        if (closed) return;
        try {
          controller.enqueue(encoder.encode(chunk));
        } catch {
          closed = true;
        }
      };
      const tick = async () => {
        if (closed || ticking || request.signal.aborted) return;
        ticking = true;
        try {
          const current = await getRoom(code);
          if (!current) {
            send(`${pad}data: ${JSON.stringify({ type: "TABLE_CLOSED" })}\n\n`);
            cleanup();
            try {
              controller.close();
            } catch {
              /* already closed */
            }
            return;
          }
          const payload = snapshot(current);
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
      const cleanup = () => {
        if (closed) return;
        closed = true;
        clearInterval(poll);
        releaseEventStream(viewer);
        request.signal.removeEventListener("abort", cleanup);
      };
      request.signal.addEventListener("abort", cleanup);
      void tick();
    },
    cancel() {
      closed = true;
      releaseEventStream(viewer);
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