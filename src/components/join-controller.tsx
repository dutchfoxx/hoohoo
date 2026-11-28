"use client";

import { FormEvent, useEffect, useMemo, useState, type ReactNode } from "react";
import Link from "next/link";
import { Brain } from "lucide-react";
import { listenRoom, postRoom } from "@/lib/multiplayer/client";
import { normalizeRoomCode, type ClientQuestion, type Standing, type WireMessage } from "@/lib/multiplayer/protocol";
import { formatSignedPoints } from "@/lib/scoring";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

const PLAYER_KEY = (code: string) => `whos-the-hoohoo-player-${code}`;

export function JoinController({ code: rawCode }: { code: string }) {
  const code = normalizeRoomCode(rawCode) ?? "";
  const [name, setName] = useState("");
  const [playerId, setPlayerId] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [state, setState] = useState<Extract<WireMessage, { type: "STATE_SYNC" }> | null>(null);
  const [draft, setDraft] = useState("");
  const [now, setNow] = useState(0);

  useEffect(() => {
    if (!code) return;
    return listenRoom(code, (message) => {
      if (message.type === "STATE_SYNC") setState(message);
    });
  }, [code]);

  useEffect(() => {
    const tick = () => setNow(Date.now());
    tick();
    const id = window.setInterval(tick, 250);
    return () => window.clearInterval(id);
  }, []);

  const me = state?.players.find((player) => player.id === playerId);
  const question = state?.question;
  const remaining = remainingSeconds(question, now);

  async function join(event: FormEvent) {
    event.preventDefault();
    if (!code) return;
    setBusy(true);
    setError(null);
    try {
      const saved = window.sessionStorage.getItem(PLAYER_KEY(code)) ?? undefined;
      const result = await postRoom(code, { type: "JOIN", playerName: name, playerId: saved });
      if (!result.playerId) throw new Error("Need a pub name.");
      window.sessionStorage.setItem(PLAYER_KEY(code), result.playerId);
      setPlayerId(result.playerId);
    } catch (joinError) {
      setError(joinError instanceof Error ? joinError.message : "Could not find that table.");
    } finally {
      setBusy(false);
    }
  }

  async function lock(input: string, mode: "type" | "choice") {
    if (!playerId || !code || me?.locked) return;
    setBusy(true);
    setError(null);
    try {
      await postRoom(code, { type: "SUBMIT_ANSWER", playerId, input, mode });
    } catch (lockError) {
      setError(lockError instanceof Error ? lockError.message : "Could not lock that in.");
    } finally {
      setBusy(false);
    }
  }

  if (!code) {
    return (
      <JoinShell>
        <p className="text-sm text-ink-soft">That is not a table code.</p>
      </JoinShell>
    );
  }

  if (!playerId) {
    return (
      <JoinShell>
        <p className="text-[0.65rem] font-semibold tracking-[0.22em] text-brass-deep uppercase">Table {code}</p>
        <h1 className="font-display mt-1 text-3xl text-ink">What do they call you?</h1>
        <p className="mt-2 text-sm text-ink-soft">Nickname only — no account or app sign-in.</p>
        <form onSubmit={join} className="mt-4">
          <Input
            value={name}
            maxLength={14}
            autoComplete="nickname"
            placeholder="Pub name"
            onChange={(event) => setName(event.target.value)}
            className="h-12 bg-white/60 text-lg"
          />
          <Button type="submit" className="mt-3 h-11 w-full" disabled={busy || name.trim().length < 1}>
            Take a stool
          </Button>
        </form>
        {error ? <p className="mt-2 text-sm text-claret">{error}</p> : null}
      </JoinShell>
    );
  }

  if (state?.phase === "results") {
    return (
      <JoinShell>
        <h1 className="font-display text-3xl text-ink">Last orders</h1>
        <StandingsList standings={state.standings ?? []} me={playerId} />
      </JoinShell>
    );
  }

  if (state?.phase === "reveal" && state.reveal) {
    const mine = state.reveal.results.find((result) => result.id === playerId);
    return (
      <JoinShell>
        <p className="text-[0.65rem] font-semibold tracking-[0.22em] text-brass-deep uppercase">
          Question {state.roundIndex} of {state.roundTotal}
        </p>
        <p className="font-display mt-2 text-2xl text-ink">{state.reveal.answer}</p>
        {mine ? (
          <p className="mt-2 text-lg text-ink">
            {mine.status === "correct" ? "Not a hoohoo." : mine.status === "close" ? "Close — no points." : "Hoohoo."}{" "}
            <span className="font-display">{formatSignedPoints(mine.delta)}</span>
          </p>
        ) : null}
        {state.reveal.note ? <p className="mt-3 text-sm leading-snug text-ink-soft">{state.reveal.note}</p> : null}
        <StandingsList standings={state.standings ?? []} me={playerId} />
      </JoinShell>
    );
  }

  if (state?.phase === "question" && question) {
    return (
      <JoinShell>
        <p className="text-[0.65rem] font-semibold tracking-[0.22em] text-brass-deep uppercase">
          Question {question.index} of {question.total}
          {remaining !== null ? ` · ${remaining}s` : ""}
        </p>
        <h1 className="font-display mt-2 text-2xl leading-snug text-ink">{question.prompt}</h1>
        {question.image ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img src={question.image} alt={question.imageAlt ?? ""} className="mt-3 max-h-40 w-full object-contain" />
        ) : null}
        {me?.locked ? (
          <p className="mt-4 text-sm text-moss">Locked in. Eyes on the telly.</p>
        ) : (
          <>
            <form
              className="mt-4"
              onSubmit={(event) => {
                event.preventDefault();
                void lock(draft, "type");
              }}
            >
              <Input
                value={draft}
                autoComplete="off"
                autoCapitalize="off"
                spellCheck={false}
                placeholder="Type it · look at the telly"
                onChange={(event) => setDraft(event.target.value)}
                className="h-12 bg-white/60 text-lg"
              />
              <Button type="submit" className="mt-2 h-11 w-full" disabled={busy}>
                Lock it in
              </Button>
            </form>
            <div className="mt-3 grid gap-2">
              {question.choicesShuffled.map((choice) => (
                <Button
                  key={choice}
                  type="button"
                  variant="outline"
                  className="h-auto min-h-10 whitespace-normal px-3 py-2 text-left"
                  disabled={busy}
                  onClick={() => void lock(choice, "choice")}
                >
                  {choice}
                </Button>
              ))}
            </div>
          </>
        )}
        {error ? <p className="mt-2 text-sm text-claret">{error}</p> : null}
      </JoinShell>
    );
  }

  return (
    <JoinShell>
      <p className="text-[0.65rem] font-semibold tracking-[0.22em] text-brass-deep uppercase">Table {code}</p>
          <h1 className="font-display mt-1 text-3xl text-ink">You are in, {me?.name ?? (name || "regular")}.</h1>
      <p className="mt-2 text-sm text-ink-soft">Wait for the host to deal. The telly has the questions.</p>
      <ul className="mt-4 flex flex-wrap gap-1.5">
        {(state?.players ?? []).map((player) => (
          <li
            key={player.id}
            className="rounded-full border border-paper-edge bg-paper px-2.5 py-1 text-sm text-ink"
          >
            {player.name}
          </li>
        ))}
      </ul>
    </JoinShell>
  );
}

function JoinShell({ children }: { children: ReactNode }) {
  return (
    <main className="mx-auto flex min-h-full w-full max-w-md flex-1 flex-col px-4 py-8">
      <Link href="/" className="brand-mark self-start" aria-label="Home">
        <span className="brand-icon">
          <Brain className="size-5" strokeWidth={1.9} />
        </span>
      </Link>
      <section className="paper mt-6 rounded-2xl p-5">{children}</section>
    </main>
  );
}

function StandingsList({ standings, me }: { standings: Standing[]; me: string }) {
  const rows = useMemo(
    () => [...standings].sort((a, b) => a.rank - b.rank || a.name.localeCompare(b.name)),
    [standings],
  );
  if (rows.length === 0) return null;
  return (
    <ol className="mt-4 space-y-1.5">
      {rows.map((row) => (
        <li
          key={row.id}
          className={`flex items-center justify-between rounded-lg px-2.5 py-1.5 text-sm ${
            row.id === me ? "bg-white/70 text-ink" : "text-ink"
          }`}
        >
          <span>
            {row.rank}. {row.name}
          </span>
          <span className="font-display">{row.score}</span>
        </li>
      ))}
    </ol>
  );
}

function remainingSeconds(question: ClientQuestion | undefined, now: number): number | null {
  if (!question?.timerEndsAt) return null;
  return Math.max(0, Math.ceil((question.timerEndsAt - now) / 1000));
}
