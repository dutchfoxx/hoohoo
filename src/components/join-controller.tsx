"use client";

import { FormEvent, useEffect, useState, type ReactNode } from "react";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { AnswerControls, DoubleAnswerControls, lockDualAnswer } from "@/components/answer-controls";
import { CategoryPill } from "@/components/subject-chip";
import { hidesStake, subjectLine } from "@/lib/quiz";
import { subjectIcon } from "@/lib/subject-icons";
import { AnimatedStandings } from "@/components/leaderboard";
import { listenRoom, postRoom } from "@/lib/multiplayer/client";
import { normalizeRoomCode, type ClientQuestion, type WireMessage } from "@/lib/multiplayer/protocol";
import { formatSignedPoints, type AnswerMode } from "@/lib/scoring";
import { HoohooFaceCapture, PlayerFace } from "@/components/hoohoo-face";
import { QuestionAudio } from "@/components/question-audio";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

const PLAYER_KEY = (code: string) => `whos-the-hoohoo-player-${code}`;
const TOKEN_KEY = (code: string) => `whos-the-hoohoo-token-${code}`;
const DISPLAY_NAME_KEY = (code: string) => `whos-the-hoohoo-name-${code}`;
const FACE_KEY = (code: string) => `whos-the-hoohoo-face-${code}`;

export function JoinController({ code: rawCode }: { code: string }) {
  const code = normalizeRoomCode(rawCode) ?? "";
  const joinKey = useSearchParams().get("k")?.trim() ?? "";
  const [name, setName] = useState("");
  const [face, setFace] = useState<string | null>(null);
  const [playerId, setPlayerId] = useState<string | null>(null);
  const [playerToken, setPlayerToken] = useState<string | null>(null);
  const [joinedName, setJoinedName] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [state, setState] = useState<Extract<WireMessage, { type: "STATE_SYNC" }> | null>(null);
  const [draft, setDraft] = useState("");
  const [answerMode, setAnswerMode] = useState<AnswerMode>("type");
  const [closed, setClosed] = useState(false);
  const [now, setNow] = useState(0);
  const [audioTimerEndsAt, setAudioTimerEndsAt] = useState<number | null>(null);

  useEffect(() => {
    if (!code) return;
    const savedId = window.sessionStorage.getItem(PLAYER_KEY(code));
    const savedToken = window.sessionStorage.getItem(TOKEN_KEY(code));
    const savedName = window.sessionStorage.getItem(DISPLAY_NAME_KEY(code));
    const savedFace = window.sessionStorage.getItem(FACE_KEY(code));
    if (savedFace) setFace(savedFace);
    if (savedId && savedToken) {
      setPlayerId(savedId);
      setPlayerToken(savedToken);
      if (savedName) setJoinedName(savedName);
    }
  }, [code]);

  useEffect(() => {
    if (!code) return;
    return listenRoom(code, (message) => {
      if (message.type === "TABLE_CLOSED") {
        setClosed(true);
        setState(null);
        window.sessionStorage.removeItem(PLAYER_KEY(code));
        window.sessionStorage.removeItem(TOKEN_KEY(code));
        window.sessionStorage.removeItem(DISPLAY_NAME_KEY(code));
        setPlayerId(null);
        setPlayerToken(null);
        return;
      }
      if (message.type === "STATE_SYNC") setState(message);
    }, joinKey);
  }, [code, playerToken, joinKey]);

  useEffect(() => {
    const tick = () => setNow(Date.now());
    tick();
    const id = window.setInterval(tick, 250);
    return () => window.clearInterval(id);
  }, []);

  const me = state?.players.find((player) => player.name === (joinedName || name));
  const question = state?.question;
  const questionKey = question ? `${question.index}:${question.audio ?? ""}` : "";

  useEffect(() => {
    setAudioTimerEndsAt(null);
    setAnswerMode("type");
    setDraft("");
  }, [questionKey]);

  const remaining = remainingSeconds(question, now, audioTimerEndsAt);

  async function join(event: FormEvent) {
    event.preventDefault();
    if (!code) return;
    setBusy(true);
    setError(null);
    try {
      const saved = window.sessionStorage.getItem(PLAYER_KEY(code)) ?? undefined;
      const savedToken = window.sessionStorage.getItem(TOKEN_KEY(code)) ?? undefined;
      const result = await postRoom(code, {
        type: "JOIN",
        playerName: name,
        playerId: saved,
        playerToken: savedToken,
        joinKey,
        ...(face ? { playerFace: face } : {}),
      });
      if (!result.playerId || !result.playerToken) throw new Error("Need a pub name.");
      window.sessionStorage.setItem(PLAYER_KEY(code), result.playerId);
      window.sessionStorage.setItem(TOKEN_KEY(code), result.playerToken);
      window.sessionStorage.setItem(DISPLAY_NAME_KEY(code), result.playerName ?? name);
      if (face) window.sessionStorage.setItem(FACE_KEY(code), face);
      setPlayerId(result.playerId);
      setPlayerToken(result.playerToken);
      setJoinedName(result.playerName ?? name);
    } catch (joinError) {
      setError(joinError instanceof Error ? joinError.message : "Could not find that table.");
    } finally {
      setBusy(false);
    }
  }

  async function lock(input: string, mode: "type" | "choice") {
    if (!playerId || !playerToken || !code || me?.locked) return;
    setBusy(true);
    setError(null);
    try {
      await postRoom(code, { type: "SUBMIT_ANSWER", playerId, playerToken, input, mode });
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

  if (closed) {
    return (
      <JoinShell>
        <h1 className="font-display text-3xl text-ink">Table’s packed up.</h1>
        <p className="mt-2 text-sm text-ink-soft">The host closed this game.</p>
        <Link href="/" className="mt-4 inline-block text-sm text-brass-deep underline-offset-4 hover:underline">
          Home
        </Link>
      </JoinShell>
    );
  }

  if (!playerId) {
    return (
      <JoinShell>
        <p className="text-[0.65rem] font-semibold tracking-[0.22em] text-brass-deep uppercase">Table {code}</p>
        <h1 className="font-display mt-1 text-3xl text-ink">Join!</h1>
        <HoohooFaceCapture
          value={face}
          onChange={(next) => {
            setFace(next);
            if (next) window.sessionStorage.setItem(FACE_KEY(code), next);
            else window.sessionStorage.removeItem(FACE_KEY(code));
          }}
        />
        <form onSubmit={join} className="mt-4">
          <Input
            value={name}
            maxLength={14}
            autoComplete="nickname"
            placeholder="Name"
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
        <AnimatedStandings standings={state.standings ?? []} me={playerId} />
      </JoinShell>
    );
  }

  if (state?.phase === "leaderboard") {
    return (
      <JoinShell>
        <p className="text-[0.65rem] font-semibold tracking-[0.22em] text-brass-deep uppercase">
          Question {state.roundIndex} of {state.roundTotal}
        </p>
        <h1 className="font-display mt-1 text-3xl text-ink">The table</h1>
        <AnimatedStandings
          standings={state.standings ?? []}
          results={state.reveal?.results}
          me={playerId}
          shout
        />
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
        <p className="font-display mt-3 text-4xl leading-[0.95] text-ink sm:text-5xl">{state.reveal.answer}</p>
        {mine ? (
          <p className="mt-3 text-lg text-ink">
            {mine.status === "correct" ? "Not a hoohoo." : mine.status === "close" ? "Close — no points." : "Hoohoo."}{" "}
            <span className="font-display">{formatSignedPoints(mine.delta)}</span>
          </p>
        ) : null}
        {state.reveal.note ? <p className="mt-3 text-sm leading-snug text-ink-soft">{state.reveal.note}</p> : null}
        <p className="mt-4 text-sm text-ink-soft">Eyes on the telly for the table.</p>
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
        <div className="mt-2">
          <CategoryPill icon={subjectIcon(question)} label={subjectLine(question)} />
        </div>
        <h1 className="font-display mt-1.5 text-2xl leading-snug text-ink">{question.prompt}</h1>
        {question.image ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img
            src={question.image}
            alt={question.imageAlt ?? ""}
            className="mt-3 max-h-[42vh] w-full object-contain"
          />
        ) : null}
        {question.audio ? (
          <QuestionAudio
            src={question.audio}
            autoPlay
            onFirstPlayEnded={() => {
              const seconds = question.timerSeconds ?? 0;
              if (seconds > 0) setAudioTimerEndsAt(Date.now() + seconds * 1000);
            }}
          />
        ) : null}
        {me?.locked ? (
          <p className="mt-4 text-sm text-moss">Locked in. Eyes on the telly.</p>
        ) : question.fields && question.fields.length > 0 ? (
          <DoubleAnswerControls
            key={questionKey}
            difficulty={question.difficulty}
            fields={question.fields.map((field) => ({
              key: field.key,
              label: field.label,
              icon: field.icon,
              choices: field.choicesShuffled,
            }))}
            onComplete={(locks) => {
              const payload = lockDualAnswer(locks);
              void lock(payload.input, payload.mode);
            }}
            disabled={busy}
          />
        ) : (
          <AnswerControls
            difficulty={question.difficulty}
            draft={draft}
            onDraft={setDraft}
            answerMode={answerMode === "choice" ? "choice" : "type"}
            choiceOptions={question.choicesShuffled}
            onSwitchToChoices={() => setAnswerMode("choice")}
            onType={() => void lock(draft, "type")}
            onChoice={(option) => void lock(option, "choice")}
            onPass={() => void lock("", "type")}
            disabled={busy}
            hiddenStake={hidesStake(question)}
            inputId="join-answer"
          />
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
            key={player.name}
            className="inline-flex items-center gap-1.5 rounded-full border border-paper-edge bg-paper px-2.5 py-1 text-sm text-ink"
          >
            <PlayerFace face={player.face} className="size-6" />
            {player.name}
          </li>
        ))}
      </ul>
    </JoinShell>
  );
}

function JoinShell({ children }: { children: ReactNode }) {
  return (
    <main className="flex min-h-dvh flex-1 flex-col sm:mx-auto sm:max-w-md sm:px-4 sm:py-8">
      <section className="paper flex min-h-dvh flex-1 flex-col rounded-none p-5 sm:min-h-0 sm:rounded-2xl">
        {children}
      </section>
    </main>
  );
}

function remainingSeconds(
  question: ClientQuestion | undefined,
  now: number,
  audioTimerEndsAt: number | null,
): number | null {
  const end = question?.audio ? audioTimerEndsAt : question?.timerEndsAt;
  if (!end) return null;
  return Math.max(0, Math.ceil((end - now) / 1000));
}
