"use client";

import { QrCode } from "@/components/qr-code";
import type { PublicPlayer } from "@/lib/multiplayer/protocol";

export function PubTable({
  joinUrl,
  players,
  onKick,
}: {
  joinUrl: string;
  players: PublicPlayer[];
  onKick: (playerId: string) => void;
}) {
  return (
    <div className="mt-4 rounded-2xl border border-paper-edge bg-paper p-4 sm:p-5 shadow-sm">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-stretch">
        <div className="mx-auto w-44 shrink-0 sm:mx-0 [&_svg]:size-full">
          <QrCode value={joinUrl} label="Scan to join the table" />
        </div>
        <div className="flex min-w-0 flex-1 flex-col justify-center">
          {players.length === 0 ? (
            <p className="text-sm text-ink-soft">Waiting for players…</p>
          ) : (
            <ul className="flex flex-wrap gap-2">
              {players.map((player) => (
                <li
                  key={player.id}
                  className="inline-flex items-center gap-1 rounded-full border border-paper-edge bg-white/50 px-3 py-1.5 text-sm text-ink"
                >
                  {player.name}
                  <button
                    type="button"
                    aria-label={`Remove ${player.name}`}
                    className="text-ink-soft hover:text-claret"
                    onClick={() => onKick(player.id)}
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