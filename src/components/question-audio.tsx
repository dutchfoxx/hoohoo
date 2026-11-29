"use client";

import { useEffect, useRef, useState } from "react";
import { Pause, Volume2 } from "lucide-react";
import { Button } from "@/components/ui/button";

export const AUDIO_REPLAY_GAP_MS = 5000;
const PLAYS_PER_LISTEN = 2;

type Phase = "idle" | "playing" | "gap" | "done";

export function QuestionAudio({
  src,
  autoPlay = false,
  compact = false,
  onFirstPlayEnded,
}: {
  src: string;
  autoPlay?: boolean;
  compact?: boolean;
  onFirstPlayEnded?: () => void;
}) {
  const audioRef = useRef<HTMLAudioElement | null>(null);
  const gapTimer = useRef<number | null>(null);
  const playCount = useRef(0);
  const [phase, setPhase] = useState<Phase>("idle");
  const firstEnded = useRef(false);
  const onFirstEndedRef = useRef(onFirstPlayEnded);
  onFirstEndedRef.current = onFirstPlayEnded;
  const [gapLeft, setGapLeft] = useState(5);
  const [blocked, setBlocked] = useState(false);

  useEffect(() => {
    playCount.current = 0;
    firstEnded.current = false;
    setPhase("idle");
    setBlocked(false);
    setGapLeft(5);
    const node = audioRef.current;
    if (node) {
      node.pause();
      node.currentTime = 0;
    }
    if (gapTimer.current !== null) {
      window.clearTimeout(gapTimer.current);
      gapTimer.current = null;
    }
    if (!autoPlay) return;
    const wait = window.setTimeout(() => {
      void startListen();
    }, 80);
    return () => {
      window.clearTimeout(wait);
      if (gapTimer.current !== null) window.clearTimeout(gapTimer.current);
      audioRef.current?.pause();
    };
    // src/autoPlay identity is the listen; startListen reads the current node.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [src, autoPlay]);

  useEffect(() => {
    return () => {
      if (gapTimer.current !== null) window.clearTimeout(gapTimer.current);
      audioRef.current?.pause();
    };
  }, []);

  async function startListen() {
    const node = audioRef.current;
    if (!node) return;
    if (gapTimer.current !== null) {
      window.clearTimeout(gapTimer.current);
      gapTimer.current = null;
    }
    playCount.current = 0;
    setGapLeft(5);
    node.pause();
    node.currentTime = 0;
    await playOnce(node);
  }

  async function playOnce(node: HTMLAudioElement) {
    playCount.current += 1;
    setPhase("playing");
    try {
      node.currentTime = 0;
      await node.play();
      setBlocked(false);
    } catch {
      playCount.current = Math.max(0, playCount.current - 1);
      setPhase("idle");
      setBlocked(true);
    }
  }

  function handleEnded() {
    const node = audioRef.current;
    if (!node) return;
    if (playCount.current === 1 && !firstEnded.current) {
      firstEnded.current = true;
      onFirstEndedRef.current?.();
    }
    if (playCount.current >= PLAYS_PER_LISTEN) {
      setPhase("done");
      return;
    }
    setPhase("gap");
    const started = Date.now();
    const tick = () => {
      const left = Math.max(0, AUDIO_REPLAY_GAP_MS - (Date.now() - started));
      setGapLeft(Math.ceil(left / 1000));
      if (left <= 0) {
        gapTimer.current = null;
        void playOnce(node);
        return;
      }
      gapTimer.current = window.setTimeout(tick, 200);
    };
    tick();
  }

  const label =
    phase === "playing"
      ? "Playing"
      : phase === "gap"
        ? `Again in ${gapLeft}`
        : phase === "done"
          ? "Play again"
          : blocked
            ? "Tap to play"
            : "Play";

  return (
    <div
      className={`audio-frame overflow-hidden rounded-xl border border-paper-edge bg-white/40 ${
        compact ? "audio-frame-compact mt-3" : "mt-4"
      }`}
    >
      <audio
        ref={audioRef}
        src={src}
        preload="auto"
        playsInline
        onEnded={handleEnded}
      />
      <div className="flex items-center gap-3 px-3 py-3 sm:px-4 sm:py-3.5">
        <Button
          type="button"
          variant="outline"
          className="h-11 w-11 shrink-0 rounded-full p-0"
          aria-label={phase === "playing" ? "Pause clip" : "Play clip twice"}
          onClick={() => {
            const node = audioRef.current;
            if (!node) return;
            if (phase === "playing") {
              node.pause();
              setPhase("idle");
              return;
            }
            void startListen();
          }}
        >
          {phase === "playing" ? (
            <Pause className="size-4" aria-hidden />
          ) : (
            <Volume2 className="size-4" aria-hidden />
          )}
        </Button>
        <div className="min-w-0">
          <p className="text-sm font-medium text-ink">{label}</p>
          <p className="text-xs text-ink-soft">Clip, five-second pause, clip again.</p>
        </div>
      </div>
    </div>
  );
}

export function preloadAudio(src: string): void {
  const audio = new Audio();
  audio.preload = "auto";
  audio.src = src;
}
