"use client";

import { QrCode } from "@/components/qr-code";
import type { PublicPlayer } from "@/lib/multiplayer/protocol";

export function PubTable({
  code,
  joinUrl,
  players,
  hostPlays,
  onHostPlays,
  onKick,
}: {
  code: string;
  joinUrl: string;
  players: PublicPlayer[];
  hostPlays: boolean;
  onHostPlays: (on: boolean) => void;
  onKick: (playerId: string) => void;
}) {
  return (
    <div className="mt-4 rounded-2xl border border-paper-edge bg-paper p-4 sm:p-5 shadow-sm">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-start">
        <div className="mx-auto w-40 shrink-0 sm:mx-0">
          <QrCode value={joinUrl} label={`Join table ${code}`} />
        </div>
        <div className="min-w-0 flex-1">
          <p className="text-[0.65rem] font-semibold tracking-[0.22em] text-brass-deep uppercase">
            Pub table
          </p>
          <p className="font-display mt-1 text-4xl tracking-[0.18em] text-ink">{code}</p>
          <p className="mt-1 text-sm text-ink-soft">
            Phones scan the code or open {joinUrl.replace(/^https?:\/\//, "")}. Guests only need a pub
            name — no login.
          </p>
          <label className="mt-3 flex items-center gap-2 text-sm text-ink">
            <input
              type="checkbox"
              checked={hostPlays}
              onChange={(event) => onHostPlays(event.target.checked)}
              className="size-4 accent-moss"
            />
            Host also plays
          </label>
          <p className="mt-3 text-[0.65rem] font-semibold tracking-[0.16em] text-brass-deep uppercase">
            Regulars
          </p>
          {players.length === 0 ? (
            <p className="mt-1 text-sm text-ink-soft">Waiting for the first stool to scrape back.</p>
          ) : (
            <ul className="mt-2 flex flex-wrap gap-1.5">
              {players.map((player) => (
                <li
                  key={player.id}
                  className="inline-flex items-center gap-1 rounded-full border border-paper-edge bg-paper px-2.5 py-1 text-sm text-ink"
                >
                  {player.name}
                  <button
                    type="button"
                    aria-label={`Kick ${player.name}`}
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
