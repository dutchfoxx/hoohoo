import { connection } from "next/server";
import { createRoom } from "@/lib/multiplayer/hub";

export async function POST() {
  await connection();
  try {
    const room = await createRoom();
    return Response.json(room);
  } catch (error) {
    console.error("POST /api/room:", error);
    return Response.json({ error: "Could not open a table." }, { status: 500 });
  }
}
