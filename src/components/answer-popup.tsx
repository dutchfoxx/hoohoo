"use client";

import { useEffect, useState, type Ref } from "react";
import { ArrowRight, Trophy } from "lucide-react";
import { FunFact } from "@/components/fun-fact";
import { QuestionFigure } from "@/components/map-figure";
import { QuestionAudio } from "@/components/question-audio";
import { OverlayPortal } from "@/components/overlay-portal";
import { PinMap } from "@/components/pin-map";
import { DifficultyNote } from "@/components/question-feedback";
import { Button } from "@/components/ui/button";
import { formatSignedPoints } from "@/lib/scoring";
import type { Question } from "@/lib/types";

export function AnswerPopup({
  answer,
  verdict,
  points,
  status,
  written,
  writtenVerb,
  note,
  question,
  pinGuess,
  pinPoints,
  pinPicked,
  nextLabel,
  nextDisabled,
  countdown,
  countdownMax,
  onNext,
  nextRef,
  onFeedbackOpen,
  hostOnly,
}: {
  answer: string;
  verdict: string;
  points: number;
  status: "correct" | "close" | "wrong" | "passed" | "timed";
  written?: string;
  writtenVerb?: string;
  note?: string;
  question: Question;
  pinGuess?: { x: number; y: number };
  pinPoints?: number;
  pinPicked?: string;
  nextLabel: string;
  nextDisabled?: boolean;
  countdown: number | null;
  countdownMax: number;
  onNext: () => void;
  nextRef?: Ref<HTMLButtonElement>;
  onFeedbackOpen?: (open: boolean) => void;
  hostOnly?: boolean;
}) {
  return (
    <OverlayPortal>
    <div className="answer-veil fixed inset-0 z-[200] flex items-end justify-center sm:items-center" role="presentation">
      <div className="absolute inset-0 bg-baize-deep/72" />
      <div
        role="dialog"
        aria-modal="true"
        aria-labelledby="answer-popup-title"
        className="answer-pop paper relative mb-0 flex max-h-[90vh] w-full max-w-xl flex-col overflow-y-auto rounded-t-3xl px-5 pt-6 pb-5 shadow-2xl sm:mb-8 sm:rounded-3xl sm:px-8 sm:pt-8 sm:pb-6"
      >
        {hostOnly ? null : (
          <p className={`relative z-10 shrink-0 font-display text-lg sm:text-xl ${tone(status)}`}>
            {verdict}
            <PopupPoints value={points} />
          </p>
        )}
        <p
          id="answer-popup-title"
          className="relative z-10 mt-2 shrink-0 font-display text-4xl leading-[0.95] text-ink sm:mt-3 sm:text-6xl"
        >
          {answer}
        </p>
        <AnswerMedia
          question={question}
          pinGuess={pinGuess}
          pinPoints={pinPoints}
          pinPicked={pinPicked}
        />
        {written && status !== "correct" ? (
          <p className="mt-2 text-sm text-ink-soft">
            You {writtenVerb ?? "wrote"} “{written}”.
          </p>
        ) : null}
        <FunFact text={note} />
        <div className="relative mt-5 w-full overflow-hidden rounded-lg">
          <Button
            ref={nextRef}
            type="button"
            className="h-11 w-full justify-center text-base sm:h-12"
            disabled={nextDisabled}
            onClick={onNext}
          >
            <span className="inline-flex items-center justify-center gap-2">
              {nextLabel === "See the scores" ? (
                <Trophy className="size-5" />
              ) : (
                <ArrowRight className="size-5" />
              )}
              <span>{nextDisabled ? "Scoring the table…" : nextLabel}</span>
              {countdown !== null && !nextDisabled ? (
                <span className="font-sans text-sm font-normal text-ink-soft">· {countdown}s</span>
              ) : null}
            </span>
          </Button>
          {countdown !== null && !nextDisabled ? (
            <div className="reveal-advance-bar pointer-events-none" aria-hidden>
              <span style={{ width: `${(countdown / countdownMax) * 100}%` }} />
            </div>
          ) : null}
        </div>
        <div className="mt-4">
          <DifficultyNote question={question} onOpenChange={onFeedbackOpen} />
        </div>
      </div>
    </div>
    </OverlayPortal>
  );
}

function AnswerMedia({
  question,
  pinGuess,
  pinPoints,
  pinPicked,
}: {
  question: Question;
  pinGuess?: { x: number; y: number };
  pinPoints?: number;
  pinPicked?: string;
}) {
  if (question.audio) return <QuestionAudio src={question.audio} compact />;
  if (!question.image) return null;
  if (question.topic === "Pin the capital" || question.topic === "Pin the country") {
    return (
      <PinMap
        src={question.image}
        target={question.pinTarget ?? ""}
        pickedCode={pinPicked}
        disabled
        preview
        mode={question.topic === "Pin the capital" ? "capital" : "country"}
        guess={pinGuess}
        points={pinPoints}
      />
    );
  }
  return <QuestionFigure src={question.image} preview />;
}

function tone(status: "correct" | "close" | "wrong" | "passed" | "timed"): string {
  if (status === "correct") return "text-moss";
  if (status === "close" || status === "timed") return "text-brass-deep";
  return "text-claret";
}

function PopupPoints({ value }: { value: number }) {
  const [shown, setShown] = useState(0);

  useEffect(() => {
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduced || value === 0) {
      const id = window.setTimeout(() => setShown(value), 0);
      return () => window.clearTimeout(id);
    }
    let frame = 0;
    const started = performance.now();
    const tick = (now: number) => {
      const t = Math.min(1, (now - started) / 680);
      const eased = 1 - (1 - t) ** 3;
      setShown(Math.round(value * eased));
      if (t < 1) frame = requestAnimationFrame(tick);
      else setShown(value);
    };
    frame = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(frame);
  }, [value]);

  const label = shown === 0 && value > 0 ? "+0" : formatSignedPoints(shown);
  return (
    <span className={`verdict-points tabular-nums ${value > 0 ? "is-up" : "is-down"}`}>
      {label}
      <span className="verdict-points-unit">pts</span>
    </span>
  );
}
