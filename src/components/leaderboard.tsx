"use client";

import { useEffect, useMemo, useState, type Ref } from "react";
import { ArrowRight, Trophy } from "lucide-react";
import { OverlayPortal } from "@/components/overlay-portal";
import { boardCallouts } from "@/lib/multiplayer/grade";
import type { PlayerResult, Standing } from "@/lib/multiplayer/protocol";
import { formatSignedPoints } from "@/lib/scoring";
import { Button } from "@/components/ui/button";

const ROW = 58;

export function LeaderboardPopup({
  standings,
  results,
  me,
  nextLabel,
  countdown,
  countdownMax,
  onNext,
  nextRef,
}: {
  standings: Standing[];
  results?: PlayerResult[];
  me?: string | null;
  nextLabel: string;
  countdown: number | null;
  countdownMax: number;
  onNext: () => void;
  nextRef?: Ref<HTMLButtonElement>;
}) {
  return (
    <OverlayPortal>
    <div className="answer-veil fixed inset-0 z-[200] flex items-end justify-center sm:items-center" role="presentation">
      <div className="absolute inset-0 bg-baize-deep/72" />
      <div
        role="dialog"
        aria-modal="true"
        aria-labelledby="leaderboard-title"
        className="answer-pop paper relative mb-0 max-h-[90vh] w-full max-w-xl overflow-y-auto rounded-t-3xl px-5 pt-6 pb-5 shadow-2xl sm:mb-8 sm:rounded-3xl sm:px-8 sm:pt-8 sm:pb-6"
      >
        <p className="text-[0.65rem] font-semibold tracking-[0.22em] text-brass-deep uppercase">The table</p>
        <h2 id="leaderboard-title" className="font-display mt-1 text-3xl text-ink sm:text-4xl">
          Leaderboard
        </h2>
        <AnimatedStandings standings={standings} results={results} me={me} shout />
        <div className="relative mt-5 w-full overflow-hidden rounded-lg">
          <Button
            ref={nextRef}
            type="button"
            className="h-11 w-full justify-center text-base sm:h-12"
            onClick={onNext}
          >
            <span className="inline-flex items-center justify-center gap-2">
              {nextLabel === "See the scores" ? (
                <Trophy className="size-5" />
              ) : (
                <ArrowRight className="size-5" />
              )}
              <span>{nextLabel}</span>
              {countdown !== null ? (
                <span className="font-sans text-sm font-normal text-ink-soft">· {countdown}s</span>
              ) : null}
            </span>
          </Button>
          {countdown !== null ? (
            <div className="reveal-advance-bar pointer-events-none" aria-hidden>
              <span style={{ width: `${(countdown / countdownMax) * 100}%` }} />
            </div>
          ) : null}
        </div>
      </div>
    </div>
    </OverlayPortal>
  );
}

export function AnimatedStandings({
  standings,
  results,
  me,
  shout = false,
}: {
  standings: Standing[];
  results?: PlayerResult[];
  me?: string | null;
  shout?: boolean;
}) {
  const rows = useMemo(
    () => [...standings].sort((a, b) => a.rank - b.rank || a.name.localeCompare(b.name)),
    [standings],
  );
  const byId = useMemo(() => new Map((results ?? []).map((result) => [result.id, result])), [results]);
  const callouts = useMemo(() => boardCallouts(rows), [rows]);
  const [moved, setMoved] = useState(false);
  const [shown, setShown] = useState<"none" | "einstein" | "both">("none");

  useEffect(() => {
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduced) {
      const id = window.setTimeout(() => setMoved(true), 0);
      return () => window.clearTimeout(id);
    }
    let frame2 = 0;
    const frame1 = requestAnimationFrame(() => {
      frame2 = requestAnimationFrame(() => setMoved(true));
    });
    return () => {
      cancelAnimationFrame(frame1);
      cancelAnimationFrame(frame2);
    };
  }, []);

  useEffect(() => {
    if (!shout || (!callouts.einstein && !callouts.hoohoo)) return;
    const first = window.setTimeout(() => setShown(callouts.einstein ? "einstein" : "both"), 720);
    const both = window.setTimeout(() => setShown("both"), 1680);
    return () => {
      window.clearTimeout(first);
      window.clearTimeout(both);
    };
  }, [shout, callouts.einstein, callouts.hoohoo]);

  if (rows.length === 0) return null;

  const showEinstein = shown !== "none" && callouts.einstein;
  const showHoohoo = shown === "both" && callouts.hoohoo;

  return (
    <div className="mt-4">
      {shout && (showEinstein || showHoohoo) ? (
        <div className="mb-3 space-y-1.5 text-center" aria-live="polite">
          {showEinstein ? (
            <p className="board-callout font-display text-xl text-brass-deep sm:text-2xl">
              We have a new Einstein
              <span className="mt-0.5 block text-ink">{callouts.einstein?.name}</span>
            </p>
          ) : null}
          {showHoohoo ? (
            <p className="board-callout font-display text-xl text-claret sm:text-2xl">
              We have a new HooHoo
              <span className="mt-0.5 block text-ink">{callouts.hoohoo?.name}</span>
            </p>
          ) : null}
        </div>
      ) : null}
      <div className="relative" style={{ height: rows.length * ROW }}>
        {rows.map((row) => {
          const from = (row.previousRank ?? row.rank) - row.rank;
          const result = byId.get(row.id);
          const climb = (row.previousRank ?? row.rank) - row.rank;
          return (
            <div
              key={row.id}
              className={`board-row absolute inset-x-0 flex items-center justify-between rounded-xl px-3 ${
                row.id === me ? "bg-white/70" : "bg-white/35"
              }`}
              style={{
                top: (row.rank - 1) * ROW,
                height: ROW - 6,
                transform: moved ? "translateY(0)" : `translateY(${from * ROW}px)`,
                transition: moved ? "transform 0.72s cubic-bezier(0.22, 1, 0.36, 1)" : "none",
              }}
            >
              <span className="min-w-0 pr-3">
                <span className="font-display text-lg text-ink">
                  {row.rank}. {row.name}
                </span>
                {climb !== 0 ? (
                  <span className={`ml-2 text-xs font-medium ${climb > 0 ? "text-moss" : "text-claret"}`}>
                    {climb > 0 ? `↑${climb}` : `↓${Math.abs(climb)}`}
                  </span>
                ) : null}
                {result ? (
                  <span className="mt-0.5 block truncate text-[0.7rem] text-ink-soft">
                    {result.input ? `“${result.input}”` : "passed"} · {formatSignedPoints(result.delta)}
                  </span>
                ) : null}
              </span>
              <span className="font-display shrink-0 text-xl tabular-nums text-ink">{row.score}</span>
            </div>
          );
        })}
      </div>
    </div>
  );
}
