"use client";

import { createElement, useCallback, useEffect, useMemo, useRef, useState, useSyncExternalStore, type FormEvent, type ReactNode } from "react";
import {
  Brain,
  Headphones,
  Image as ImageIcon,
  LayoutGrid,
  Map as MapIcon,
  SendHorizontal,
  Play,
  SkipForward,
  User,
  Users,
  type LucideIcon,
} from "lucide-react";
import { AnswerPopup } from "@/components/answer-popup";
import { FunFact } from "@/components/fun-fact";
import { LanguageMenu } from "@/components/language-menu";
import { LeaderboardPopup } from "@/components/leaderboard";
import { MediaCredit, QuestionFigure, preloadPicture } from "@/components/map-figure";
import { preloadAudio, QuestionAudio } from "@/components/question-audio";
import { CopyFeedbackButton, QuestionFeedback } from "@/components/question-feedback";
import { PinMap, preloadPinMap } from "@/components/pin-map";
import { PubTable } from "@/components/pub-table";
import { SubjectChip } from "@/components/subject-chip";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Slider } from "@/components/ui/slider";
import { buildFourChoices, isChoiceCorrect } from "@/lib/choices";
import { dealQuestions } from "@/lib/deal-round";
import { matchAnswer } from "@/lib/match";
import {
  difficultyLabel,
  poolFor,
  scoreLine,
  subjectLine,
  type PlayMode,
  type PoolCard,
  type RoundSettings,
  type TimerSeconds,
} from "@/lib/quiz";
import {
  cardMaxPoints,
  formatPoints,
  formatSignedPoints,
  markPoints,
  pinCapitalStatus,
  stakeColorTier,
  stakePoints,
  tierScore,
  type AnswerMode,
} from "@/lib/scoring";
import {
  AUDIO_TOPICS,
  GENERAL_CATEGORIES,
  IMAGE_TOPICS,
  MAP_TOPIC_ROWS,
  MAP_TOPICS,
  MAX_DIFFICULTY,
  SUBJECT_ROWS,
  type AudioTopic,
  type Category,
  type ImageTopic,
  type MapTopic,
  type MatchVia,
  type Question,
} from "@/lib/types";
import { AUDIO_TOPIC_ICONS, CATEGORY_ICONS, IMAGE_TOPIC_ICONS, MAP_TOPIC_ICONS } from "@/lib/subject-icons";
import { fetchAnswers, listenRoom, openTable, postRoom, type Table } from "@/lib/multiplayer/client";
import { gradeLockedAnswer, standingsFromResults, toPlayerResults } from "@/lib/multiplayer/grade";
import type { ClientQuestion, PlayerResult, PublicPlayer, Standing, WireMessage } from "@/lib/multiplayer/protocol";

const STORAGE_KEY = "whos-the-hoohoo-v1";
const LEGACY_STORAGE_KEYS = ["last-orders-v1", "the-snug-v5"];
const REVEAL_AUTO_ADVANCE_SECONDS = 10;

const ROUND_LENGTHS = [10, 20, 30, 40, 50] as const;
const TIMERS: { seconds: TimerSeconds; label: string }[] = [
  { seconds: 0, label: "Off" },
  { seconds: 10, label: "10s" },
  { seconds: 15, label: "15s" },
  { seconds: 20, label: "20s" },
];

function snapRoundCount(count: number): number {
  return ROUND_LENGTHS.reduce((best, step) =>
    Math.abs(step - count) < Math.abs(best - count) ? step : best,
  );
}

type Screen = "start" | "play" | "results";

type Mark = {
  question: Question;
  input: string;
  status: "correct" | "close" | "wrong" | "passed" | "timed";
  mode: AnswerMode;
  via?: MatchVia;
  matched?: string;
  pinPoints?: number;
  pinGuess?: { x: number; y: number };
};

const DEFAULTS: RoundSettings = {
  categories: [...GENERAL_CATEGORIES],
  imageTopics: [...IMAGE_TOPICS],
  mapTopics: [...MAP_TOPICS],
  audioTopics: [...AUDIO_TOPICS],
  count: 10,
  minDifficulty: 2,
  maxDifficulty: 3,
  timerSeconds: 0,
  playMode: "single",
};

function parseSettings(raw: string): RoundSettings | null {
  try {
    const value = JSON.parse(raw) as Partial<RoundSettings>;
    const renamed: Record<string, string> = {
      Language: "Linguistics",
      History: "History & Treaties",
      Treaties: "History & Treaties",
      Science: "Science & Astronomy",
      Astronomy: "Science & Astronomy",
    };
    let categories = [
      ...new Set((value.categories ?? []).map((category) => renamed[String(category)] ?? category)),
    ].filter((category): category is Category =>
      (GENERAL_CATEGORIES as readonly string[]).includes(category),
    );
    if (categories.length >= 14) {
      categories = [...GENERAL_CATEGORIES];
    }
    let imageTopics = (value.imageTopics ?? [])
      .map((topic) => (String(topic) === "Art" ? "Art pieces" : topic))
      .filter((topic): topic is ImageTopic =>
        (IMAGE_TOPICS as readonly string[]).includes(topic),
      );
    if (imageTopics.length >= IMAGE_TOPICS.length - 1) {
      imageTopics = [...IMAGE_TOPICS];
    } else if (value.imageTopics === undefined) {
      imageTopics = [...IMAGE_TOPICS];
    }
    let mapTopics = [
      ...new Set(
        (value.mapTopics ?? []).map((topic) =>
          String(topic) === "Rivers" || String(topic) === "Lakes" ? "Rivers & Lakes" : topic,
        ),
      ),
    ].filter((topic): topic is MapTopic => (MAP_TOPICS as readonly string[]).includes(topic));
    if (mapTopics.length >= MAP_TOPICS.length - 1) {
      mapTopics = [...MAP_TOPICS];
    } else if (value.mapTopics === undefined) {
      mapTopics = [...MAP_TOPICS];
    }
    let audioTopics = (value.audioTopics ?? []).filter((topic): topic is AudioTopic =>
      (AUDIO_TOPICS as readonly string[]).includes(topic),
    );
    if (value.audioTopics === undefined) {
      audioTopics = [...AUDIO_TOPICS];
    }
    const count = Number(value.count);
    const minDifficulty = Number(value.minDifficulty);
    const maxDifficulty = Number(value.maxDifficulty);
    const rawTimer = Number(value.timerSeconds);
    const timerSeconds: TimerSeconds =
      rawTimer === 10 || rawTimer === 15 || rawTimer === 20 ? rawTimer : rawTimer === 5 ? 10 : 0;
    const playMode: PlayMode = value.playMode === "multi" ? "multi" : "single";
    const roundCount = snapRoundCount(count);
    if (
      !Number.isInteger(count) ||
      !ROUND_LENGTHS.includes(roundCount as (typeof ROUND_LENGTHS)[number]) ||
      !Number.isInteger(minDifficulty) ||
      !Number.isInteger(maxDifficulty) ||
      minDifficulty < 1 ||
      maxDifficulty < 1 ||
      minDifficulty > MAX_DIFFICULTY ||
      maxDifficulty > MAX_DIFFICULTY
    ) {
      return null;
    }
    return {
      categories,
      imageTopics,
      mapTopics,
      audioTopics,
      count: roundCount,
      minDifficulty,
      maxDifficulty,
      timerSeconds,
      playMode,
    };
  } catch {
    return null;
  }
}

let memory: RoundSettings = DEFAULTS;
let loaded = false;

function commitSettings(next: RoundSettings) {
  memory = next;
  loaded = true;
  window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
  window.dispatchEvent(new Event("snug-settings"));
}

function subscribeSettings(callback: () => void) {
  const onStorage = (event: StorageEvent) => {
    if (event.key !== STORAGE_KEY) return;
    memory = event.newValue ? (parseSettings(event.newValue) ?? DEFAULTS) : DEFAULTS;
    loaded = true;
    callback();
  };
  window.addEventListener("storage", onStorage);
  window.addEventListener("snug-settings", callback);
  return () => {
    window.removeEventListener("storage", onStorage);
    window.removeEventListener("snug-settings", callback);
  };
}

function serverSettings(): RoundSettings {
  return DEFAULTS;
}

function readSettings(): RoundSettings {
  if (!loaded) {
    loaded = true;
    const saved =
      window.localStorage.getItem(STORAGE_KEY) ??
      LEGACY_STORAGE_KEYS.map((key) => window.localStorage.getItem(key)).find(Boolean) ??
      null;
    memory = saved ? (parseSettings(saved) ?? DEFAULTS) : DEFAULTS;
  }
  return memory;
}

function numbers(value: number | readonly number[]): number[] {
  return typeof value === "number" ? [value] : [...value];
}

function pointsOf(mark: Mark): number {
  if (typeof mark.pinPoints === "number") return mark.pinPoints;
  return markPoints({
    status: mark.status,
    mode: mark.mode,
    difficulty: mark.question.difficulty,
  });
}

function verdictPhrase(mark: Mark): string {
  if (mark.status === "passed") return "You bottled it.";
  if (mark.status === "timed") return "Too slow. Hoohoo.";
  if (typeof mark.pinPoints === "number") {
    const max = mark.question.pinMax ?? 100;
    if (mark.pinPoints <= 0) return "Hoohoo.";
    if (mark.pinPoints < max * 0.5) return "Hoohoo-adjacent.";
    if (mark.pinPoints < max) return "We'll accept it!";
    return "Not a hoohoo.";
  }
  if (mark.status === "wrong") return "Hoohoo.";
  if (mark.status === "close") return "Close — no points.";
  if (mark.via === "typo") return "We'll accept it!";
  return "Not a hoohoo.";
}

function tone(status: Mark["status"]): string {
  if (status === "correct") return "text-moss";
  if (status === "close") return "text-brass-deep";
  if (status === "timed") return "text-brass-deep";
  return "text-claret";
}

function ptsLabel(value: number): string {
  return `${formatPoints(value)} pts`;
}

function isCountryPin(question: Question): boolean {
  return question.topic === "Pin the country";
}

function isCapitalPin(question: Question): boolean {
  return question.topic === "Pin the capital";
}

function isPinPlay(question: Question): boolean {
  return isCountryPin(question) || isCapitalPin(question);
}

const JACKPOT_STAKE = stakePoints(5, "type");

function stakePillClass(points: number): string {
  const tier = stakeColorTier(points);
  const jackpot = points === JACKPOT_STAKE ? " stake-pill-jackpot" : "";
  return `stake-pill stake-pill-compact stake-pill-${tier}${jackpot}`;
}

function StakePill({
  points,
  level,
  stacked = false,
  className = "",
}: {
  points: number;
  level?: number;
  stacked?: boolean;
  className?: string;
}) {
  const label = points > 0 ? `${formatSignedPoints(points)} pts` : "0 pts";
  if (stacked && level != null) {
    return (
      <span className={`${stakePillClass(points)} stake-pill-stack tabular-nums ${className}`}>
        <span className="stake-pill-level">Level {level}</span>
        <span className="stake-pill-points">{label}</span>
      </span>
    );
  }
  return <span className={`${stakePillClass(points)} tabular-nums ${className}`}>{label}</span>;
}

function toClientQuestion(
  question: Question,
  index: number,
  total: number,
  timerSeconds: number,
): ClientQuestion {
  return {
    index: index + 1,
    total,
    category: question.category,
    topic: question.topic,
    difficulty: question.difficulty,
    stake: stakePoints(question.difficulty, "type"),
    penalty: tierScore(question.difficulty).mcqWrong,
    prompt: question.prompt,
    image: question.image,
    imageAlt: question.imageAlt,
    audio: question.audio,
    choicesShuffled: buildFourChoices(question),
    timerSeconds: timerSeconds > 0 ? timerSeconds : undefined,
    timerEndsAt:
      timerSeconds > 0 && !question.audio ? Date.now() + timerSeconds * 1000 : null,
  };
}

function subjectIcon(question: Question): LucideIcon {
  if (question.category === "Maps") {
    return question.topic && question.topic in MAP_TOPIC_ICONS
      ? MAP_TOPIC_ICONS[question.topic as MapTopic]
      : MapIcon;
  }
  if (question.category === "Images") {
    return question.topic && question.topic in IMAGE_TOPIC_ICONS
      ? IMAGE_TOPIC_ICONS[question.topic as ImageTopic]
      : ImageIcon;
  }
  if (question.category === "Audio") {
    return question.topic && question.topic in AUDIO_TOPIC_ICONS
      ? AUDIO_TOPIC_ICONS[question.topic as AudioTopic]
      : Headphones;
  }
  return CATEGORY_ICONS[question.category];
}

function ScoreHud({ score, onCard = false }: { score: number; onCard?: boolean }) {
  const [shown, setShown] = useState(score);
  const [flash, setFlash] = useState<"up" | "down" | null>(null);
  const [pop, setPop] = useState<number | null>(null);
  const shownRef = useRef(score);

  useEffect(() => {
    const from = shownRef.current;
    const to = score;
    if (from === to) return;
    const change = to - from;
     setFlash(change > 0 ? "up" : "down");
    setPop(change);
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduced) {
      shownRef.current = to;
      setShown(to);
    } else {
      let frame = 0;
      const started = performance.now();
      const tick = (now: number) => {
        const t = Math.min(1, (now - started) / 700);
        const eased = 1 - (1 - t) ** 3;
        const value = Math.round(from + (to - from) * eased);
        shownRef.current = value;
        setShown(value);
        if (t < 1) frame = requestAnimationFrame(tick);
        else {
          shownRef.current = to;
          setShown(to);
        }
      };
      frame = requestAnimationFrame(tick);
      const idle = window.setTimeout(() => {
        setFlash(null);
        setPop(null);
      }, 1100);
      return () => {
        cancelAnimationFrame(frame);
        window.clearTimeout(idle);
      };
    }
    const idle = window.setTimeout(() => {
      setFlash(null);
      setPop(null);
    }, 1100);
    return () => window.clearTimeout(idle);
  }, [score]);

  const idle = flash === "up" ? "text-moss" : flash === "down" ? "text-claret" : onCard ? "text-ink" : "text-chalk";
  const pts = onCard ? "text-ink-soft" : "text-chalk/55";

  return (
    <div className="relative shrink-0 min-w-[4.5rem] text-right" aria-live="polite">
      <p
        className={`font-display text-xl leading-none tabular-nums transition-colors duration-300 sm:text-2xl ${idle}`}
      >
        {formatPoints(shown)}
        <span className={`ml-1 align-middle font-sans text-xs tracking-normal sm:text-sm ${pts}`}>pts</span>
      </p>
      {pop !== null && pop !== 0 ? (
        <p
          className={`score-delta pointer-events-none absolute -top-4 right-0 font-display text-xl ${
            pop > 0 ? "text-moss" : "text-claret"
          }`}
        >
          {formatSignedPoints(pop)}
        </p>
      ) : null}
    </div>
  );
}

export function Quiz({ catalog }: { catalog: PoolCard[] }) {
  const settings = useSyncExternalStore(subscribeSettings, readSettings, serverSettings);
  const [screen, setScreen] = useState<Screen>("start");
  const [round, setRound] = useState<Question[]>([]);
  const [index, setIndex] = useState(0);
  const [draft, setDraft] = useState("");
  const [marks, setMarks] = useState<Mark[]>([]);
  const [revealed, setRevealed] = useState<Mark | null>(null);
  const [answerMode, setAnswerMode] = useState<AnswerMode>("type");
  const [choiceOptions, setChoiceOptions] = useState<string[]>([]);
  const [missedOnly, setMissedOnly] = useState(false);
  const [timer, setTimer] = useState<{ id: string; seconds: number; limit: number } | null>(null);
  const [audioHeard, setAudioHeard] = useState(false);
  const [revealCountdown, setRevealCountdown] = useState<number | null>(null);
  const [feedbackOpen, setFeedbackOpen] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);
  const nextRef = useRef<HTMLButtonElement>(null);
  const answerModeRef = useRef(answerMode);
  const [table, setTable] = useState<Table | null>(null);
  const [roomPlayers, setRoomPlayers] = useState<PublicPlayer[]>([]);
  const [hostPlays, setHostPlays] = useState(true);
  const [hostPlayerId, setHostPlayerId] = useState<string | null>(null);
  const [hostPlayerToken, setHostPlayerToken] = useState<string | null>(null);
  const [tableBusy, setTableBusy] = useState(false);
  const [tableError, setTableError] = useState<string | null>(null);
  const [playerResults, setPlayerResults] = useState<PlayerResult[] | null>(null);
  const [tableStandings, setTableStandings] = useState<Standing[] | null>(null);
  const [revealView, setRevealView] = useState<"answer" | "board">("answer");
  const revealViewRef = useRef<"answer" | "board">("answer");
  const revealKeyRef = useRef<string | null>(null);
  const tableRef = useRef<Table | null>(null);
  const question = round[index];
  const multi = (settings.playMode ?? "single") === "multi";

  useEffect(() => {
    setAudioHeard(!question?.audio);
  }, [question?.id, question?.audio]);

  useEffect(() => {
    answerModeRef.current = answerMode;
  }, [answerMode]);

  useEffect(() => {
    tableRef.current = table;
  }, [table]);

  useEffect(() => {
    if (multi) return;
    const id = window.setTimeout(() => {
      setTable(null);
      setHostPlayerId(null);
      setTableError(null);
    }, 0);
    return () => window.clearTimeout(id);
  }, [multi]);

  const openingTable = useRef(false);

  function ensureMultiTable() {
    if (screen !== "start" || !multi || table || openingTable.current) return;
    openingTable.current = true;
    setTableBusy(true);
    setTableError(null);
    void openTable()
      .then(async (created) => {
        setTable(created);
        try {
          await postRoom(created.code, {
            type: "HOST_PLAYS",
            hostSecret: created.hostSecret,
            on: true,
          });
          const joined = await postRoom(created.code, { type: "JOIN", playerName: "Host" });
          if (joined.playerId) setHostPlayerId(joined.playerId);
          if (joined.playerToken) setHostPlayerToken(joined.playerToken);
          setHostPlays(true);
        } catch {
          setTableError("Could not ready the room.");
        }
      })
      .catch((error) => {
        setTableError(error instanceof Error ? error.message : "Could not open a table.");
      })
      .finally(() => {
        openingTable.current = false;
        setTableBusy(false);
      });
  }

  useEffect(() => {
    if (screen !== "start" || !multi || table) return;
    const id = window.setTimeout(() => ensureMultiTable(), 0);
    return () => window.clearTimeout(id);
  }, [screen, multi, table]);

  useEffect(() => {
    if (!table) {
      const id = window.setTimeout(() => setRoomPlayers([]), 0);
      return () => window.clearTimeout(id);
    }
    return listenRoom(table.code, (message: WireMessage) => {
      if (message.type === "STATE_SYNC") {
        setRoomPlayers(message.players);
        setHostPlays(message.hostPlays);
        if (message.reveal) setPlayerResults(message.reveal.results);
        if (message.standings?.length) setTableStandings(message.standings);
        if (message.phase === "leaderboard") {
          revealViewRef.current = "board";
          setRevealView("board");
        }
      }
    });
  }, [table]);

  useEffect(() => {
    if (!table || !revealed || !question || screen !== "play") return;
    const key = `${question.id}:${index}`;
    if (revealKeyRef.current === key) return;
    revealKeyRef.current = key;
    const open = table;
    const hostId = hostPlayerId;
    const plays = hostPlays;
    const mark = revealed;
    const card = question;
    void (async () => {
      try {
        if (plays && hostId && hostPlayerToken) {
          await postRoom(open.code, {
            type: "SUBMIT_ANSWER",
            playerId: hostId,
            playerToken: hostPlayerToken,
            input: mark.input,
            mode: mark.mode,
          });
        }
        const payload = await fetchAnswers(open.code, open.hostSecret);
        if ((payload.phase === "reveal" || payload.phase === "leaderboard") && payload.results?.length) {
          setPlayerResults(payload.results);
          setTableStandings(payload.standings ?? []);
          if (payload.phase === "leaderboard") {
            revealViewRef.current = "board";
            setRevealView("board");
          }
          setTableError(null);
          return;
        }
        const answers = payload.answers ?? [];
        const grades = new Map(
          answers.map((answer) => [answer.id, gradeLockedAnswer(card, answer.input, answer.mode)]),
        );
        const standings = standingsFromResults(
          answers.map((answer) => ({
            id: answer.id,
            name: answer.name,
            score: answer.score,
            streak: answer.streak,
            typedPoints: answer.typedPoints,
          })),
          answers.map((answer) => {
            const grade = grades.get(answer.id) ?? { status: "passed" as const, delta: 0 };
            return { id: answer.id, status: grade.status, delta: grade.delta, mode: answer.mode };
          }),
        );
        const results = toPlayerResults(answers, grades, standings);
        await postRoom(open.code, {
          type: "QUESTION_REVEAL",
          hostSecret: open.hostSecret,
          answer: card.answers[0] ?? "",
          note: card.note,
          results,
          standings,
        });
        setPlayerResults(results);
        setTableStandings(standings);
        setTableError(null);
      } catch (error) {
        revealKeyRef.current = null;
        setTableError(error instanceof Error ? error.message : "Could not score the table.");
      }
    })();
  }, [table, revealed, question, screen, index, hostPlayerId, hostPlayerToken, hostPlays]);

  useEffect(() => {
    if (screen !== "play" || round.length === 0) return;
    const upcoming = round.slice(index, index + 3);
    for (const card of upcoming) {
      if (card.audio) preloadAudio(card.audio);
      if (!card.image) continue;
      if (card.image.startsWith("/maps/pin")) preloadPinMap(card.image);
      else preloadPicture(card.image);
    }
  }, [screen, round, index]);

  useEffect(() => {
    if (screen !== "play") return;
    if (!revealed && answerMode === "type") {
      inputRef.current?.focus();
      return;
    }
    if (!revealed) return;
    nextRef.current?.focus();
  }, [screen, index, revealed, answerMode, revealView]);

  function advance() {
    if (!revealed) return;
    const nextMarks = [...marks, revealed];
    if (index + 1 >= round.length) {
      setMarks(nextMarks);
      setScreen("results");
      setFeedbackOpen(false);
      setRevealed(null);
      setRevealView("answer");
      revealViewRef.current = "answer";
      setPlayerResults(null);
      setTableStandings(null);
      const open = tableRef.current;
      if (open) {
        void postRoom(open.code, {
          type: "ROUND_OVER",
          hostSecret: open.hostSecret,
          standings: (tableStandings ?? playerResults ?? []).map((result) => ({
            id: result.id,
            name: result.name,
            score: result.score,
            rank: result.rank,
            streak: 0,
            typedPoints: 0,
          })),
        }).catch(() => {
          /* host can still see local scores */
        });
      }
      return;
    }
    setMarks(nextMarks);
    setIndex(index + 1);
    setDraft("");
    setFeedbackOpen(false);
    setRevealed(null);
    setRevealView("answer");
    revealViewRef.current = "answer";
    setPlayerResults(null);
    setTableStandings(null);
    revealKeyRef.current = null;
    const next = round[index + 1];
    setAnswerMode(next && isPinPlay(next) ? "pin" : "type");
    setChoiceOptions([]);
    const open = tableRef.current;
    if (open && next) {
      void postRoom(open.code, {
        type: "QUESTION_START",
        hostSecret: open.hostSecret,
        question: toClientQuestion(next, index + 1, round.length, settings.timerSeconds ?? 0),
      }).catch(() => {
        setTableError("Could not deal the next question.");
      });
    }
  }

  function nextFromReveal() {
    if (!revealed) return;
    if (table && revealViewRef.current === "answer") {
      if (playerResults === null && !tableError) return;
      revealViewRef.current = "board";
      setFeedbackOpen(false);
      setRevealCountdown(REVEAL_AUTO_ADVANCE_SECONDS);
      setRevealView("board");
      const open = tableRef.current;
      if (open) {
        void postRoom(open.code, {
          type: "SHOW_LEADERBOARD",
          hostSecret: open.hostSecret,
        }).catch(() => {
          setTableError("Could not show the table.");
        });
      }
      return;
    }
    advance();
  }

  const advanceRef = useRef(nextFromReveal);
  useEffect(() => {
    advanceRef.current = nextFromReveal;
  });

  useEffect(() => {
    if (screen !== "play" || !revealed) return;
    function onKey(event: KeyboardEvent) {
      if (feedbackOpen) return;
      if (event.key !== "Enter" || event.repeat || event.isComposing) return;
      if (event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return;
      const target = event.target;
      if (target instanceof HTMLTextAreaElement) return;
      event.preventDefault();
      advanceRef.current();
    }
    window.addEventListener("keydown", onKey, true);
    return () => window.removeEventListener("keydown", onKey, true);
  }, [screen, revealed, feedbackOpen]);

  useEffect(() => {
    if (screen !== "play" || !revealed || feedbackOpen) return;
    if (table && playerResults === null) return;
    const end = Date.now() + REVEAL_AUTO_ADVANCE_SECONDS * 1000;
    const arm = window.setTimeout(() => setRevealCountdown(REVEAL_AUTO_ADVANCE_SECONDS), 0);
    const tick = window.setInterval(() => {
      const left = Math.max(0, Math.ceil((end - Date.now()) / 1000));
      setRevealCountdown(left);
      if (left <= 0) {
        window.clearInterval(tick);
        advanceRef.current();
      }
    }, 200);
    return () => {
      window.clearTimeout(arm);
      window.clearInterval(tick);
    };
  }, [screen, revealed, index, table, playerResults, feedbackOpen, revealView]);

  useEffect(() => {
    const limit = settings.timerSeconds ?? 0;
    if (screen !== "play" || revealed || !question || limit <= 0) return;
    if (question.audio && !audioHeard) return;
    const questionId = question.id;
    const end = Date.now() + limit * 1000;
    setTimer({ id: questionId, seconds: limit, limit });
    const id = window.setInterval(() => {
      const seconds = Math.max(0, Math.ceil((end - Date.now()) / 1000));
      setTimer({ id: questionId, seconds, limit });
      if (seconds <= 0) {
        window.clearInterval(id);
        setRevealed({
          question,
          input: "",
          status: "timed",
          mode: answerModeRef.current,
        });
      }
    }, 1000);
    return () => window.clearInterval(id);
  }, [screen, revealed, question, settings.timerSeconds, audioHeard]);

  const pool = useMemo(() => poolFor(catalog, settings), [catalog, settings]);
  const settled = revealed ? [...marks, revealed] : marks;
  const scoreSoFar = settled.reduce((sum, mark) => sum + pointsOf(mark), 0);
  const streak = streakOf(settled);
  const timerLimitNow = settings.timerSeconds ?? 0;
  const timerLive =
    screen === "play" &&
    !revealed &&
    Boolean(question) &&
    timerLimitNow > 0 &&
    (!question?.audio || audioHeard);
  const remainingSeconds = timerLive
    ? timer && question && timer.id === question.id
      ? timer.seconds
      : timerLimitNow
    : null;
  const shownCountdown =
    revealed && !feedbackOpen && !(table && playerResults === null) ? revealCountdown : null;
  const onFeedbackOpen = useCallback((open: boolean) => {
    setFeedbackOpen(open);
    if (!open) setRevealCountdown(REVEAL_AUTO_ADVANCE_SECONDS);
  }, []);
  const timerLimit = timerLive ? (timer?.limit ?? timerLimitNow) : 0;
  const timerUrgent =
    remainingSeconds !== null && timerLimit > 0
      ? remainingSeconds <= Math.max(4, timerLimit * 0.3)
      : false;

  function updateSettings(next: RoundSettings | ((current: RoundSettings) => RoundSettings)) {
    commitSettings(typeof next === "function" ? next(settings) : next);
  }

  function toggleCategory(category: Category) {
    updateSettings((current) => {
      const has = current.categories.includes(category);
      const categories = has
        ? current.categories.filter((item) => item !== category)
        : [...current.categories, category];
      return { ...current, categories };
    });
  }

  function toggleImageTopic(topic: ImageTopic) {
    updateSettings((current) => {
      const has = current.imageTopics.includes(topic);
      const imageTopics = has
        ? current.imageTopics.filter((item) => item !== topic)
        : [...current.imageTopics, topic];
      return { ...current, imageTopics };
    });
  }

  function toggleMapTopic(topic: MapTopic) {
    updateSettings((current) => {
      const has = current.mapTopics.includes(topic);
      const mapTopics = has
        ? current.mapTopics.filter((item) => item !== topic)
        : [...current.mapTopics, topic];
      return { ...current, mapTopics };
    });
  }

  function toggleAudioTopic(topic: AudioTopic) {
    updateSettings((current) => {
      const currentTopics = current.audioTopics ?? [];
      const has = currentTopics.includes(topic);
      const audioTopics = has
        ? currentTopics.filter((item) => item !== topic)
        : [...currentTopics, topic];
      return { ...current, audioTopics };
    });
  }

  async function begin() {
    let dealt: Question[];
    try {
      dealt = dealQuestions(settings);
    } catch (error) {
      console.error("dealQuestions:", error);
      setTableError("Could not deal this round. Try refreshing the page.");
      return;
    }
    if (dealt.length === 0) {
      setTableError("No questions match this mix. Widen subjects or difficulty.");
      return;
    }
    if ((settings.playMode ?? "single") === "single") {
      setTable(null);
      setHostPlayerId(null);
      setTableError(null);
      tableRef.current = null;
    }
    const open = tableRef.current;
    if (open) {
      try {
        await postRoom(open.code, { type: "RESET_LOBBY", hostSecret: open.hostSecret });
      } catch {
        setTableError("Could not reset the table.");
      }
    }
    setRound(dealt);
    setIndex(0);
    setMarks([]);
    setDraft("");
    setRevealed(null);
    setRevealView("answer");
    revealViewRef.current = "answer";
    setPlayerResults(null);
    setTableStandings(null);
    revealKeyRef.current = null;
    setAnswerMode(dealt[0] && isPinPlay(dealt[0]) ? "pin" : "type");
    setChoiceOptions([]);
    setMissedOnly(false);
    setScreen("play");
    if (open && dealt[0]) {
      try {
        await postRoom(open.code, {
          type: "QUESTION_START",
          hostSecret: open.hostSecret,
          question: toClientQuestion(dealt[0], 0, dealt.length, settings.timerSeconds ?? 0),
        });
      } catch {
        setTableError("Could not deal the first question.");
      }
    }
  }

  async function openOrBegin() {
    if (multi && !table) {
      if (!tableBusy) ensureMultiTable();
      setTableError(tableError ?? "Waiting for a multiplayer table…");
      return;
    }
    setTableError(null);
    await begin();
  }

  function gradePin(code: string, name: string) {
    if (!question || revealed) return;
    const target = (question.pinTarget ?? "").toUpperCase();
    setRevealed({
      question,
      input: name,
      status: code.toUpperCase() === target ? "correct" : "wrong",
      mode: "pin",
      matched: code,
    });
  }

  function gradePinCapital(point: { x: number; y: number; points: number }) {
    if (!question || revealed) return;
    const points = Math.max(0, Math.min(100, point.points));
    setRevealed({
      question,
      input: `${Math.round(point.x)},${Math.round(point.y)}`,
      status: pinCapitalStatus(points, question.pinMax ?? 100),
      mode: "pin",
      pinPoints: points,
      pinGuess: { x: point.x, y: point.y },
    });
  }

  function switchToChoices() {
    if (!question || revealed) return;
    setAnswerMode("choice");
    setChoiceOptions(buildFourChoices(question));
    setDraft("");
  }

  function grade(passed: boolean) {
    if (!question || revealed) return;
    const input = draft.trim();
    const skipping = passed || !input;
    const result = skipping ? null : matchAnswer(input, question);
    const mark: Mark = skipping
      ? { question, input: "", status: "passed", mode: answerMode }
      : {
          question,
          input,
          status: result?.status ?? "wrong",
          mode: "type",
          via: result?.via,
          matched: result?.matched,
        };
    setRevealed(mark);
  }

  function gradeChoice(option: string) {
    if (!question || revealed || answerMode !== "choice") return;
    const mark: Mark = {
      question,
      input: option,
      status: isChoiceCorrect(option, question) ? "correct" : "wrong",
      mode: "choice",
    };
    setRevealed(mark);
  }

  function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (revealed) nextFromReveal();
    else grade(!draft.trim());
  }

  function revealTable() {
    if (!question || revealed) return;
    if (hostPlays) {
      if (isPinPlay(question)) grade(true);
      else grade(!draft.trim());
      return;
    }
    setRevealed({ question, input: "", status: "passed", mode: "type" });
  }

  function goHome() {
    setScreen("start");
    setRevealed(null);
    setRevealView("answer");
    revealViewRef.current = "answer";
    setPlayerResults(null);
    setTableStandings(null);
    window.scrollTo({ top: 0 });
  }

  const typedStake = question
    ? question.pinMax ?? stakePoints(question.difficulty, "type")
    : 0;
  const mcqStake = question ? stakePoints(question.difficulty, "choice") : 0;
  const lastQuestion = index + 1 >= round.length;
  const topicIcon = question ? subjectIcon(question) : MapIcon;

  return (
    <main className="mx-auto flex w-full max-w-3xl flex-1 flex-col px-4 py-5 sm:px-6 sm:py-8">
      <header className="mb-4 flex items-center justify-between gap-3 sm:mb-5">
        <div className="brand-mark">
          <button type="button" className="brand-icon" aria-label="Home" onClick={goHome}>
            <Brain className="size-5" strokeWidth={1.9} />
          </button>
          <h1 className="font-display min-w-0 text-[1.35rem] leading-[1.05] tracking-tight text-chalk sm:text-[2.05rem]">
            Who’s the hoohoo?
          </h1>
        </div>
        <LanguageMenu />
      </header>

      {screen === "start" ? (
        <Start
          settings={settings}
          pool={pool.length}
          hasTable={Boolean(table)}
          startBusy={tableBusy}
          tableError={tableError}
          table={
            table ? (
              <PubTable
                code={table.code}
                joinUrl={table.joinUrl}
                players={roomPlayers.filter((player) => player.name !== "Host")}
                onKick={(playerName) => {
                  void postRoom(table.code, {
                    type: "KICK",
                    hostSecret: table.hostSecret,
                    playerName,
                  }).catch(() => setTableError("Could not kick that regular."));
                }}
              />
            ) : null
          }
          onToggle={toggleCategory}
          onToggleImage={toggleImageTopic}
          onToggleTopic={toggleMapTopic}
          onToggleAudio={toggleAudioTopic}
          onSettings={updateSettings}
          onMultiTable={ensureMultiTable}
          onStart={() => void openOrBegin()}
        />
      ) : null}

      {screen === "play" && question ? (
        <div>
        <section className="paper rise overflow-hidden rounded-2xl">
          <div
            className="relative h-8 w-full bg-paper-edge"
            role="progressbar"
            aria-valuemin={1}
            aria-valuemax={round.length}
            aria-valuenow={index + 1}
            aria-valuetext={`Question ${index + 1} of ${round.length}`}
          >
            <div
              className="absolute inset-y-0 left-0 bg-brass-deep/90 transition-[width] duration-300 ease-out"
              style={{ width: `${((index + (revealed ? 1 : 0)) / round.length) * 100}%` }}
            />
            <p className="relative z-10 flex h-full items-center justify-center px-3 text-center">
              <span className="rounded bg-paper/92 px-2.5 py-0.5 text-[0.6875rem] font-sans tracking-normal text-ink shadow-sm">
                Question {index + 1} of {round.length}
              </span>
            </p>
          </div>
          <div className="p-4 sm:p-6">
            <div className="flex items-start justify-between gap-3">
              <div className="flex min-w-0 flex-1 flex-wrap items-center gap-x-2 gap-y-1 text-[0.9375rem] tracking-[0.1em] text-brass-deep uppercase sm:text-lg">
                <span className="inline-flex items-center gap-2 font-semibold text-ink">
                  {createElement(topicIcon, {
                    "aria-hidden": true,
                    className: "size-[1.05rem] shrink-0 sm:size-5",
                    strokeWidth: 1.85,
                  })}
                  {subjectLine(question)}
                </span>
                {streak >= 2 ? (
                  <span className="text-xs font-sans font-medium tracking-normal text-moss sm:text-sm">
                    {streak} in a row
                  </span>
                ) : null}
              </div>
              <ScoreHud key={round[0]?.id ?? "score"} score={scoreSoFar} onCard />
            </div>
            <h2 className="font-display mt-2.5 text-[1.375rem] leading-snug text-ink sm:mt-3 sm:text-[1.5rem]">
              {question.prompt}
            </h2>
            {table && (playerResults?.length || roomPlayers.length > 0) ? (
              <ul className="mt-3 flex flex-wrap gap-1.5">
                {(playerResults && playerResults.length > 0
                  ? playerResults.map((result) => ({
                      id: result.id,
                      name: result.name,
                      locked: true,
                      label: `${formatSignedPoints(result.delta)} pts`,
                    }))
                  : roomPlayers.map((player) => ({
                      name: player.name,
                      locked: player.locked,
                      label: player.locked ? "in" : "…",
                    }))
                ).map((player) => (
                  <li
                    key={player.name}
                    className={`rounded-full border px-2.5 py-1 text-xs ${
                      player.locked
                        ? "border-moss bg-moss/10 text-moss"
                        : "border-paper-edge bg-white/40 text-ink-soft"
                    }`}
                  >
                    {player.name} · {player.label}
                  </li>
                ))}
              </ul>
            ) : null}
            {isPinPlay(question) && question.image ? (
              <PinMap
                src={question.image}
                target={question.pinTarget ?? ""}
                pickedCode={revealed?.matched}
                disabled={Boolean(revealed) || Boolean(table && !hostPlays)}
                mode={isCapitalPin(question) ? "capital" : "country"}
                guess={revealed?.pinGuess}
                points={revealed?.pinPoints}
                onPick={gradePin}
                onDrop={gradePinCapital}
              />
            ) : question.image ? (
              <QuestionFigure
                key={question.id}
                src={question.image}
                badge={question.topic === "Brands"}
              />
            ) : question.audio ? (
              <QuestionAudio
                key={question.id}
                src={question.audio}
                autoPlay={!revealed}
                onFirstPlayEnded={() => setAudioHeard(true)}
              />
            ) : null}
            {!revealed && table && !hostPlays ? (
              <div className="mt-5">
                <p className="mb-2 text-sm text-ink-soft">Phones answer. Tap reveal when the table is in.</p>
                <Button type="button" className="h-11 w-full" onClick={revealTable}>
                  Reveal the table
                </Button>
              </div>
            ) : !revealed && isPinPlay(question) ? (
              <div className="mt-4">
                <p className="sr-only">
                  A correct tap scores {typedStake} points.
                </p>
                <Button
                  type="button"
                  variant="outline"
                  className="h-10 w-full gap-2 text-sm sm:h-11 sm:text-base"
                  onClick={() => grade(true)}
                >
                  <SkipForward className="size-4 sm:size-5" />
                  Pass ({ptsLabel(0)})
                </Button>
              </div>
            ) : !revealed ? (
              answerMode === "type" ? (
                <form onSubmit={onSubmit} className="mt-5">
                  <Label htmlFor="answer" className="sr-only">
                    Your answer — {typedStake} points if correct
                  </Label>
                  <div className="relative">
                    <StakePill
                      points={typedStake}
                      level={question.difficulty}
                      stacked
                      className="pointer-events-none absolute top-1/2 right-2.5 z-10 -translate-y-1/2 select-none sm:right-3"
                    />
                    <Input
                      ref={inputRef}
                      id="answer"
                      value={draft}
                      autoComplete="off"
                      autoCapitalize="off"
                      spellCheck={false}
                      enterKeyHint={draft.trim() ? "done" : "go"}
                      placeholder="Type the answer · Enter to pass"
                      onChange={(event) => setDraft(event.target.value)}
                      aria-describedby="answer-stake"
                      className="min-h-11! h-auto! bg-white/50 py-2.5 pr-[5.75rem] pl-3.5 text-lg! sm:min-h-12! sm:py-3 sm:pr-[6.5rem] sm:pl-4 sm:text-xl!"
                    />
                    <span id="answer-stake" className="sr-only">
                      Level {question.difficulty}. A correct typed answer scores {typedStake} points.
                    </span>
                  </div>
                  <div className="mt-2.5 flex flex-col gap-2 sm:flex-row">
                    <Button type="submit" className="h-10 flex-1 gap-2 text-sm sm:h-11 sm:text-base">
                      {draft.trim() ? (
                        <SendHorizontal className="size-4 sm:size-5" />
                      ) : (
                        <SkipForward className="size-4 sm:size-5" />
                      )}
                      {draft.trim() ? `Answer (${ptsLabel(typedStake)})` : `Pass (${ptsLabel(0)})`}
                    </Button>
                    <Button
                      type="button"
                      variant="outline"
                      className="h-10 flex-1 gap-2 text-sm sm:h-11 sm:max-w-56 sm:text-base"
                      title={`Four answers · ${formatSignedPoints(tierScore(question.difficulty).mcqCorrect)} if you are right, ${formatSignedPoints(tierScore(question.difficulty).mcqWrong)} if not`}
                      onClick={switchToChoices}
                    >
                      <LayoutGrid className="size-4 sm:size-5" />
                      Multichoice ({ptsLabel(mcqStake)})
                    </Button>
                  </div>
                </form>
              ) : (
                <div className="mt-5">
                  <div className="mb-2 flex justify-end">
                    <StakePill points={mcqStake} level={question.difficulty} stacked />
                  </div>
                  {tierScore(question.difficulty).mcqWrong < 0 ? (
                    <p className="mb-2 text-xs text-ink-soft">
                      Wrong pick scores{" "}
                      <span className="font-medium tabular-nums text-claret">
                        {formatSignedPoints(tierScore(question.difficulty).mcqWrong)}
                      </span>
                    </p>
                  ) : null}
                  <div className="grid gap-2 sm:grid-cols-2">
                    {choiceOptions.map((option) => (
                      <Button
                        key={option}
                        type="button"
                        variant="outline"
                        className="h-auto min-h-10 whitespace-normal px-3 py-2 text-left text-sm sm:min-h-11 sm:py-2.5 sm:text-base"
                        title={`${formatSignedPoints(mcqStake)} if this is right`}
                        onClick={() => gradeChoice(option)}
                      >
                      {option}
                      </Button>
                    ))}
                  </div>
                  <Button
                    type="button"
                    variant="outline"
                    className="mt-3 h-10 w-full gap-2 text-sm sm:h-11 sm:text-base"
                    onClick={() => grade(true)}
                  >
                    <SkipForward className="size-4 sm:size-5" />
                    Pass ({ptsLabel(0)})
                  </Button>
                </div>
              )
            ) : (
              <p className="mt-5 text-sm text-ink-soft">
                {table && playerResults === null ? (tableError ?? "Scoring the table…") : "The answer is up."}
              </p>
            )}
          </div>
        </section>
        {remainingSeconds !== null && timerLimit > 0 ? (
          <div
            className="relative mt-2 h-8 w-full overflow-hidden rounded-2xl bg-paper-edge"
            role="timer"
            aria-live="off"
            aria-valuemin={0}
            aria-valuemax={timerLimit}
            aria-valuenow={remainingSeconds}
            aria-valuetext={`${remainingSeconds} seconds left`}
          >
            <div
              className={`absolute inset-y-0 left-0 ${timerUrgent ? "bg-claret" : "bg-brass-deep/90"}`}
              style={{
                width: `${Math.max(0, Math.min(100, (remainingSeconds / timerLimit) * 100))}%`,
                transition: "width 1s linear, background-color 350ms ease",
              }}
            />
            <p className="relative z-10 flex h-full items-center justify-center px-3 text-center">
              <span
                className={`rounded bg-paper/92 px-2.5 py-0.5 text-[0.6875rem] font-sans tracking-normal shadow-sm ${
                  timerUrgent ? "text-claret" : "text-ink"
                }`}
              >
                {remainingSeconds}s
              </span>
            </p>
          </div>
        ) : null}
        <div className="mt-2 flex items-start justify-end gap-3">
          {question.image ? <MediaCredit text={question.imageCredit} /> : null}
        </div>
        </div>
      ) : null}

      {screen === "play" && revealed && revealView === "answer" ? (
        <AnswerPopup
          answer={revealed.question.answers[0] ?? ""}
          verdict={verdictPhrase(revealed)}
          points={pointsOf(revealed)}
          status={revealed.status}
          written={revealed.input && revealed.status !== "correct" && !isCapitalPin(revealed.question) ? revealed.input : undefined}
          writtenVerb={revealed.mode === "pin" ? "tapped" : "wrote"}
          note={revealed.question.note}
          question={revealed.question}
          pinGuess={revealed.pinGuess}
          pinPoints={revealed.pinPoints}
          pinPicked={revealed.matched}
          nextLabel={table || !lastQuestion ? "Next" : "See the scores"}
          nextDisabled={Boolean(table && playerResults === null && !tableError)}
          countdown={shownCountdown}
          countdownMax={REVEAL_AUTO_ADVANCE_SECONDS}
          onNext={nextFromReveal}
          nextRef={nextRef}
          onFeedbackOpen={onFeedbackOpen}
          hostOnly={Boolean(table && !hostPlays)}
        />
      ) : null}

      {screen === "play" && revealed && revealView === "board" ? (
        <LeaderboardPopup
          standings={tableStandings ?? []}
          results={playerResults ?? []}
          me={hostPlayerId}
          nextLabel={lastQuestion ? "See the scores" : "Next"}
          countdown={shownCountdown}
          countdownMax={REVEAL_AUTO_ADVANCE_SECONDS}
          onNext={nextFromReveal}
          nextRef={nextRef}
        />
      ) : null}

      {screen === "results" ? (
        <Results
          marks={marks}
          missedOnly={missedOnly}
          tableStandings={table ? roomPlayers : null}
          onMissedOnly={setMissedOnly}
          onAgain={begin}
          onSetup={() => setScreen("start")}
        />
      ) : null}
    </main>
  );
}

function streakOf(marks: Mark[]): number {
  let count = 0;
  for (let index = marks.length - 1; index >= 0; index--) {
    const mark = marks[index];
    if (!mark || mark.status !== "correct") break;
    count += 1;
  }
  return count;
}

function SegmentedSelector<T extends string | number>({
  value,
  options,
  onChange,
  ariaLabel,
}: {
  value: T;
  options: { value: T; label: string }[];
  onChange: (value: T) => void;
  ariaLabel: string;
}) {
  const segment = (on: boolean) =>
    `inline-flex h-7 flex-1 items-center justify-center rounded-full px-2 text-xs transition-colors ${
      on ? "bg-ink text-paper shadow-sm" : "text-ink-soft hover:text-ink"
    }`;

  return (
    <div
      className="flex w-full rounded-full border border-paper-edge bg-white/40 p-px"
      role="group"
      aria-label={ariaLabel}
    >
      {options.map((option) => (
        <button
          key={String(option.value)}
          type="button"
          aria-pressed={value === option.value}
          className={segment(value === option.value)}
          onClick={() => onChange(option.value)}
        >
          {option.label}
        </button>
      ))}
    </div>
  );
}

function PlayModeToggle({
  playMode,
  onChange,
}: {
  playMode: PlayMode;
  onChange: (mode: PlayMode) => void;
}) {
  const single = (playMode ?? "single") === "single";
  const segment = (on: boolean) =>
    `inline-flex h-7 flex-1 items-center justify-center gap-1 rounded-full px-2.5 text-xs transition-colors ${
      on ? "bg-ink text-paper shadow-sm" : "text-ink-soft hover:text-ink"
    }`;

  return (
    <div
      className="flex w-full rounded-full border border-paper-edge bg-white/40 p-px"
      role="group"
      aria-label="Play mode"
    >
      <button
        type="button"
        aria-pressed={single}
        className={segment(single)}
        onClick={() => onChange("single")}
      >
        <User aria-hidden className="size-4 shrink-0" strokeWidth={1.75} />
        Single
      </button>
      <button
        type="button"
        aria-pressed={!single}
        className={segment(!single)}
        onClick={() => onChange("multi")}
      >
        <Users aria-hidden className="size-4 shrink-0" strokeWidth={1.75} />
        Multiplayer
      </button>
    </div>
  );
}

const SETTINGS_GRID =
  "grid w-full grid-cols-1 gap-x-4 gap-y-4 sm:grid-cols-[5.25rem_minmax(0,1fr)] sm:items-center";
const SETTING_LABEL =
  "text-xs font-semibold tracking-[0.1em] text-ink-soft uppercase";
const SETTING_LABEL_SLIDER = `${SETTING_LABEL} pt-0 sm:self-start sm:pt-[0.5625rem]`;
const SETTING_FIELD = "flex w-full min-w-0 items-center";
const SECTION_TITLE = "font-display text-lg text-ink sm:text-xl";

function Start({
  settings,
  pool,
  hasTable = false,
  startBusy = false,
  tableError,
  table,
  onToggle,
  onToggleImage,
  onToggleTopic,
  onToggleAudio,
  onSettings,
  onMultiTable,
  onStart,
}: {
  settings: RoundSettings;
  pool: number;
  hasTable?: boolean;
  startBusy?: boolean;
  tableError?: string | null;
  table?: ReactNode;
  onToggle: (category: Category) => void;
  onToggleImage: (topic: ImageTopic) => void;
  onToggleTopic: (topic: MapTopic) => void;
  onToggleAudio: (topic: AudioTopic) => void;
  onSettings: (next: RoundSettings | ((current: RoundSettings) => RoundSettings)) => void;
  onMultiTable: () => void;
  onStart: () => void;
}) {
  const low = Math.min(settings.minDifficulty, settings.maxDifficulty);
  const high = Math.max(settings.minDifficulty, settings.maxDifficulty);
  const deal = pool > 0 ? settings.count : 0;
  const timer = settings.timerSeconds ?? 0;
  const multi = (settings.playMode ?? "single") === "multi";
  const startLabel =
    pool === 0 ? "Choose at least one subject" : `Start ${deal} question${deal === 1 ? "" : "s"}`;

  return (
    <div className="flex flex-col gap-4">
      {multi && (table || startBusy) ? (
        <div className="order-first">
          {table ?? (
            <div className="rounded-2xl border border-paper-edge bg-paper p-6 text-sm text-ink-soft">
              Waiting for players
            </div>
          )}
        </div>
      ) : null}
      <section className="paper rounded-2xl p-4 sm:p-6">
        <div className={SETTINGS_GRID}>
          <Label className={SETTING_LABEL}>Mode</Label>
          <div className={SETTING_FIELD}>
            <PlayModeToggle
              playMode={settings.playMode ?? "single"}
              onChange={(playMode) => {
                onSettings((current) => ({ ...current, playMode }));
                if (playMode === "multi") onMultiTable();
              }}
            />
          </div>

          <Label className={SETTING_LABEL}>Timer</Label>
          <div className={SETTING_FIELD}>
            <SegmentedSelector
              value={timer}
              ariaLabel="Round timer"
              options={TIMERS.map((choice) => ({ value: choice.seconds, label: choice.label }))}
              onChange={(seconds) =>
                onSettings((current) => ({ ...current, timerSeconds: seconds }))
              }
            />
          </div>

          <Label className={SETTING_LABEL_SLIDER}>Difficulty</Label>
          <div className={`${SETTING_FIELD} sm:items-start`}>
            <Slider
              min={1}
              max={MAX_DIFFICULTY}
              step={1}
              minStepsBetweenValues={0}
              value={[low, high]}
              onValueChange={(value) => {
                const [minDifficulty, maxDifficulty] = numbers(value);
                if (minDifficulty && maxDifficulty) {
                  onSettings((current) => ({ ...current, minDifficulty, maxDifficulty }));
                }
              }}
              className="w-full"
              thumbLabels
              aria-label={`Difficulty ${low} to ${high}`}
            />
          </div>

          <Label className={SETTING_LABEL_SLIDER}>Questions</Label>
          <div className={`${SETTING_FIELD} sm:items-start`}>
            <Slider
              min={10}
              max={50}
              step={10}
              value={[snapRoundCount(settings.count)]}
              onValueChange={(value) => {
                const [count] = numbers(value);
                if (count) onSettings((current) => ({ ...current, count: snapRoundCount(count) }));
              }}
              className="w-full"
              thumbLabels
              aria-label={`${snapRoundCount(settings.count)} questions per round`}
            />
          </div>
        </div>

        <hr className="mt-6 border-paper-edge" />

        <div className="mt-6 flex items-baseline justify-between gap-3">
          <h2 className={SECTION_TITLE}>Subjects</h2>
          <div className="flex gap-2 text-xs sm:text-sm">
            <button
              type="button"
              className="text-ink-soft underline-offset-4 hover:underline"
              onClick={() =>
                onSettings((current) => ({ ...current, categories: [...GENERAL_CATEGORIES] }))
              }
            >
              All
            </button>
            <button
              type="button"
              className="text-ink-soft underline-offset-4 hover:underline"
              onClick={() => onSettings((current) => ({ ...current, categories: [] }))}
            >
              None
            </button>
          </div>
        </div>
        <div className="chip-rows mt-3">
          {SUBJECT_ROWS.map((row) => (
            <div key={row.join("|")} className="chip-row">
              {row.map((category) => (
                <SubjectChip
                  key={category}
                  icon={CATEGORY_ICONS[category]}
                  label={category}
                  pressed={settings.categories.includes(category)}
                  onClick={() => onToggle(category)}
                />
              ))}
            </div>
          ))}
        </div>

        <div className="mt-6 flex items-baseline justify-between gap-3">
          <h2 className={SECTION_TITLE}>Images</h2>
          <div className="flex gap-2 text-xs sm:text-sm">
            <button
              type="button"
              className="text-ink-soft underline-offset-4 hover:underline"
              onClick={() => onSettings((current) => ({ ...current, imageTopics: [...IMAGE_TOPICS] }))}
            >
              All
            </button>
            <button
              type="button"
              className="text-ink-soft underline-offset-4 hover:underline"
              onClick={() => onSettings((current) => ({ ...current, imageTopics: [] }))}
            >
              None
            </button>
          </div>
        </div>
        <div className="mt-3 flex flex-wrap gap-1.5 sm:gap-2">
          {IMAGE_TOPICS.map((topic) => (
            <SubjectChip
              key={topic}
              icon={IMAGE_TOPIC_ICONS[topic]}
              label={topic}
              pressed={(settings.imageTopics ?? []).includes(topic)}
              onClick={() => onToggleImage(topic)}
            />
          ))}
        </div>

        <div className="mt-6 flex items-baseline justify-between gap-3">
          <h2 className={SECTION_TITLE}>Maps</h2>
          <div className="flex gap-2 text-xs sm:text-sm">
            <button
              type="button"
              className="text-ink-soft underline-offset-4 hover:underline"
              onClick={() => onSettings((current) => ({ ...current, mapTopics: [...MAP_TOPICS] }))}
            >
              All
            </button>
            <button
              type="button"
              className="text-ink-soft underline-offset-4 hover:underline"
              onClick={() => onSettings((current) => ({ ...current, mapTopics: [] }))}
            >
              None
            </button>
          </div>
        </div>
        <div className="chip-rows mt-3">
          {MAP_TOPIC_ROWS.map((row) => (
            <div key={row.join("|")} className="chip-row">
              {row.map((topic) => (
                <SubjectChip
                  key={topic}
                  icon={MAP_TOPIC_ICONS[topic]}
                  label={topic}
                  pressed={settings.mapTopics.includes(topic)}
                  onClick={() => onToggleTopic(topic)}
                />
              ))}
            </div>
          ))}
        </div>

        <div className="mt-6 flex items-baseline justify-between gap-3">
          <h2 className={SECTION_TITLE}>Audio</h2>
          <div className="flex gap-2 text-xs sm:text-sm">
            <button
              type="button"
              className="text-ink-soft underline-offset-4 hover:underline"
              onClick={() => onSettings((current) => ({ ...current, audioTopics: [...AUDIO_TOPICS] }))}
            >
              All
            </button>
            <button
              type="button"
              className="text-ink-soft underline-offset-4 hover:underline"
              onClick={() => onSettings((current) => ({ ...current, audioTopics: [] }))}
            >
              None
            </button>
          </div>
        </div>
        <div className="mt-3 flex flex-wrap gap-1.5 sm:gap-2">
          {AUDIO_TOPICS.map((topic) => (
            <SubjectChip
              key={topic}
              icon={AUDIO_TOPIC_ICONS[topic]}
              label={topic}
              pressed={(settings.audioTopics ?? []).includes(topic)}
              onClick={() => onToggleAudio(topic)}
            />
          ))}
        </div>

        <hr className="mt-6 border-paper-edge" />

        <Button
          type="button"
          className="mt-6 h-11 w-full gap-2 border-moss bg-moss text-sm text-chalk hover:bg-moss/90 sm:text-base disabled:border-paper-edge disabled:bg-paper-edge disabled:text-ink-soft"
          disabled={
            pool === 0 || (startBusy && !hasTable) || (multi && !hasTable)
          }
          onClick={onStart}
        >
          {pool > 0 ? <Play className="size-4 sm:size-5" aria-hidden /> : null}
          {startLabel}
        </Button>
        {tableError ? <p className="mt-2 text-sm text-claret">{tableError}</p> : null}
      </section>
      <p
        className="picture-credit mt-2 text-right text-[0.6875rem] leading-snug tracking-wide text-ink-soft"
        aria-live="polite"
      >
        {pool === 0
          ? "No questions in this mix"
          : `${pool.toLocaleString("en-GB")} question${pool === 1 ? "" : "s"} in this mix`}
      </p>
    </div>
  );
}

function Results({
  marks,
  missedOnly,
  tableStandings,
  onMissedOnly,
  onAgain,
  onSetup,
}: {
  marks: Mark[];
  missedOnly: boolean;
  tableStandings?: PublicPlayer[] | null;
  onMissedOnly: (value: boolean) => void;
  onAgain: () => void;
  onSetup: () => void;
}) {
  const earned = marks.reduce((sum, mark) => sum + pointsOf(mark), 0);
  const available = marks.reduce((sum, mark) => sum + cardMaxPoints(mark.question), 0);
  const visible = missedOnly ? marks.filter((mark) => mark.status !== "correct") : marks;
  const standings = (tableStandings ?? [])
    .slice()
    .sort((a, b) => a.rank - b.rank || b.score - a.score || a.name.localeCompare(b.name));

  return (
    <div className="flex flex-col gap-4">
      {standings.length > 0 ? (
        <section className="paper rounded-2xl p-4 sm:p-6">
          <p className="text-[0.6875rem] tracking-[0.22em] text-brass-deep uppercase">The table</p>
          <ol className="mt-3 space-y-1.5">
            {standings.map((player) => (
              <li key={`${player.rank}-${player.name}`} className="flex items-center justify-between text-sm text-ink">
                <span>
                  {player.rank}. {player.name}
                </span>
                <span className="font-display">{player.score}</span>
              </li>
            ))}
          </ol>
        </section>
      ) : null}
      <section className="board rounded-sm px-4 py-6 text-center sm:px-7 sm:py-7">
        <p className="text-[0.6875rem] tracking-[0.22em] text-brass uppercase">The scores</p>
        <p className="font-display mt-1.5 text-5xl text-chalk sm:text-6xl">
          {formatPoints(earned)}
          <span className="text-2xl text-chalk/60 sm:text-3xl"> / {formatPoints(available)}</span>
        </p>
        <p className="font-display mt-2 text-lg text-chalk sm:text-xl">{scoreLine(earned, available)}</p>
      </section>
      <section className="paper rounded-2xl p-4 sm:p-6">
        <div className="flex flex-col gap-2 sm:flex-row">
          <Button type="button" className="h-10 flex-1 text-sm sm:h-11 sm:text-base" onClick={onAgain}>
            Same settings, new questions
          </Button>
          <Button type="button" variant="outline" className="h-10 text-sm sm:h-11 sm:w-40 sm:text-base" onClick={onSetup}>
            Change the mix
          </Button>
        </div>
        <div className="mt-5 flex items-center justify-between gap-3">
          <h2 className="font-display text-lg text-ink sm:text-xl">Review</h2>
          <div className="flex items-center gap-2">
            <CopyFeedbackButton />
          <button
            type="button"
            aria-pressed={missedOnly}
            onClick={() => onMissedOnly(!missedOnly)}
            className={`min-h-9 rounded-full border px-2.5 text-xs sm:text-sm ${
              missedOnly ? "border-ink bg-ink text-paper" : "border-paper-edge text-ink-soft"
            }`}
          >
            Missed only
          </button>
          </div>
        </div>
        {visible.length === 0 ? (
          <p className="mt-4 text-sm text-ink-soft">Nothing missed. Not a hoohoo in the room.</p>
        ) : (
          <ol className="mt-4 divide-y divide-paper-edge">
            {visible.map((mark) => (
              <li key={mark.question.id} className="py-4">
                <p className="text-xs tracking-[0.16em] text-brass-deep uppercase">
                  {subjectLine(mark.question)} · {difficultyLabel(mark.question.difficulty)}
                </p>
                <p className="mt-1 text-ink">{mark.question.prompt}</p>
                {isPinPlay(mark.question) && mark.question.image ? (
                  <>
                    <PinMap
                      src={mark.question.image}
                      target={mark.question.pinTarget ?? ""}
                      pickedCode={mark.matched}
                      disabled
                      compact
                      mode={isCapitalPin(mark.question) ? "capital" : "country"}
                      guess={mark.pinGuess}
                      points={mark.pinPoints}
                    />
                    <MediaCredit text={mark.question.imageCredit} />
                  </>
                ) : mark.question.image ? (
                  <>
                    <QuestionFigure
                      key={mark.question.id}
                      src={mark.question.image}
                      compact
                      badge={mark.question.topic === "Brands"}
                    />
                    <MediaCredit text={mark.question.imageCredit} />
                  </>
                ) : mark.question.audio ? (
                  <QuestionAudio src={mark.question.audio} compact />
                ) : null}
                <p className={`mt-1 text-sm ${tone(mark.status)}`}>
                  {verdictPhrase(mark)}
                  {` · ${formatSignedPoints(pointsOf(mark))} pts`}.{" "}
                  {mark.question.answers[0]}
                  {mark.input && mark.status !== "correct" && !isCapitalPin(mark.question)
                    ? ` You ${mark.mode === "pin" ? "tapped" : "wrote"} “${mark.input}”.`
                    : ""}
                </p>
                <FunFact text={mark.question.note} />
                <div className="mt-2">
                  <QuestionFeedback question={mark.question} />
                </div>
              </li>
            ))}
          </ol>
        )}
      </section>
    </div>
  );
}
