import { connection } from "next/server";
import { getRoom, snapshot } from "@/lib/multiplayer/hub";
import { normalizeRoomCode } from "@/lib/multiplayer/protocol";

export async function GET(
  request: Request,
  { params }: { params: Promise<{ code: string }> },
) {
  await connection();
  const { code: raw } = await params;
  const code = normalizeRoomCode(raw);
  if (!code) return new Response("No table with that code.", { status: 404 });
  const room = await getRoom(code);
  if (!room) return new Response("No table with that code.", { status: 404 });

  const encoder = new TextEncoder();
  const pad = `: ${" ".repeat(2048)}\n`;
  let last = "";
  let closed = false;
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
        if (closed || request.signal.aborted) {
          cleanup();
          return;
        }
        try {
          const current = await getRoom(code);
          if (!current) {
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
        }
      };
      const poll = setInterval(() => {
        void tick();
      }, 400);
      const cleanup = () => {
        if (closed) return;
        closed = true;
        clearInterval(poll);
        request.signal.removeEventListener("abort", cleanup);
      };
      request.signal.addEventListener("abort", cleanup);
      void tick();
    },
    cancel() {
      closed = true;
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
