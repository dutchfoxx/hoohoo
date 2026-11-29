import { connection } from "next/server";
import { requireSignedIn } from "@/lib/multiplayer/identity-gate";
import { createRoom } from "@/lib/multiplayer/hub";

export async function POST(request: Request) {
  const identity = await requireSignedIn(request);
  if (identity instanceof Response) return identity;
  await connection();
  try {
    const room = await createRoom();
    return Response.json(room);
  } catch (error) {
    console.error("POST /api/room:", error);
    return Response.json({ error: "Could not open a table." }, { status: 500 });
  }
}