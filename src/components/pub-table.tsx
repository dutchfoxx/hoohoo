"use client";

import { PlayerFace } from "@/components/hoohoo-face";
import { QrCode } from "@/components/qr-code";
import type { PublicPlayer } from "@/lib/multiplayer/protocol";

export function PubTable({
  joinUrl,
  players,
  onKick,
}: {
  code: string;
  joinUrl: string;
  players: PublicPlayer[];
  onKick: (playerName: string) => void;
}) {
  return (
    <div className="rounded-none border-x-0 border-paper-edge bg-paper p-4 sm:rounded-2xl sm:border-x sm:p-5">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-center">
        <div className="mx-auto w-40 shrink-0 sm:mx-0">
          <QrCode value={joinUrl} label="Join game" />
        </div>
        <div className="min-w-0 flex-1">
          {players.length === 0 ? (
            <p className="text-sm text-ink-soft">Waiting for players</p>
          ) : (
            <ul className="flex flex-wrap gap-2">
              {players.map((player) => (
                <li
                  key={player.name}
                  className="inline-flex items-center gap-1.5 rounded-full border border-paper-edge bg-white/50 px-3 py-1.5 text-sm text-ink"
                >
                  <PlayerFace face={player.face} className="size-6" />
                  {player.name}
                  <button
                    type="button"
                    aria-label={`Remove ${player.name}`}
                    className="text-ink-soft hover:text-claret"
                    onClick={() => onKick(player.name)}
                  >
                    ×
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  );
}