import { connection, NextResponse } from "next/server";
import { resolveViewerKey } from "@/lib/multiplayer/identity-gate";
import { createRoom } from "@/lib/multiplayer/hub";
import { allowRoomCreate } from "@/lib/multiplayer/limits";
import { declaredBodyTooLarge, tooLargeResponse } from "@/lib/multiplayer/read-body";
import { hostCookieName, serializeAuthCookie } from "@/lib/multiplayer/table-cookies";

export async function POST(request: Request) {
  const viewer = await resolveViewerKey(request);
  if (viewer instanceof Response) return viewer;
  if (declaredBodyTooLarge(request)) return tooLargeResponse();
  if (!allowRoomCreate(viewer)) {
    return Response.json({ error: "Slow down — try again in a moment." }, { status: 429 });
  }
  await connection();
  try {
    const room = await createRoom(viewer);
    const response = NextResponse.json(room);
    response.headers.append(
      "Set-Cookie",
      serializeAuthCookie(request, hostCookieName(room.code), room.hostSecret),
    );
    return response;
  } catch (error) {
    if (error instanceof Error && error.message === "too_many_tables") {
      return Response.json({ error: "You already have several tables open." }, { status: 429 });
    }
    console.error("POST /api/room:", error);
    return Response.json({ error: "Could not open a table." }, { status: 500 });
  }
}