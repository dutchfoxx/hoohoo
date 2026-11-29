"use client";

import { type FormEvent, type Ref } from "react";
import { LayoutGrid, SendHorizontal, SkipForward } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import {
  formatPoints,
  formatSignedPoints,
  stakeColorTier,
  stakePoints,
  tierScore,
} from "@/lib/scoring";

const JACKPOT_STAKE = stakePoints(5, "type");

function ptsLabel(value: number): string {
  return `${formatPoints(value)} pts`;
}

function stakePillClass(points: number): string {
  const tier = stakeColorTier(points);
  const jackpot = points === JACKPOT_STAKE ? " stake-pill-jackpot" : "";
  return `stake-pill stake-pill-compact stake-pill-${tier}${jackpot}`;
}

export function StakePill({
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

export function AnswerControls({
  difficulty,
  draft,
  onDraft,
  answerMode,
  choiceOptions,
  onSwitchToChoices,
  onType,
  onChoice,
  onPass,
  disabled = false,
  inputRef,
  inputId = "answer",
}: {
  difficulty: number;
  draft: string;
  onDraft: (value: string) => void;
  answerMode: "type" | "choice";
  choiceOptions: string[];
  onSwitchToChoices: () => void;
  onType: () => void;
  onChoice: (option: string) => void;
  onPass: () => void;
  disabled?: boolean;
  inputRef?: Ref<HTMLInputElement>;
  inputId?: string;
}) {
  const typedStake = stakePoints(difficulty, "type");
  const mcqStake = stakePoints(difficulty, "choice");
  const mcqWrong = tierScore(difficulty).mcqWrong;

  function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (disabled) return;
    if (draft.trim()) onType();
    else onPass();
  }

  if (answerMode === "choice") {
    return (
      <div className="mt-5">
        <div className="mb-2 flex justify-end">
          <StakePill points={mcqStake} level={difficulty} stacked />
        </div>
        {mcqWrong < 0 ? (
          <p className="mb-2 text-xs text-ink-soft">
            Wrong pick scores{" "}
            <span className="font-medium tabular-nums text-claret">{formatSignedPoints(mcqWrong)}</span>
          </p>
        ) : null}
        <div className="grid gap-2 sm:grid-cols-2">
          {choiceOptions.map((option) => (
            <Button
              key={option}
              type="button"
              variant="outline"
              disabled={disabled}
              className="h-auto min-h-10 whitespace-normal px-3 py-2 text-left text-sm sm:min-h-11 sm:py-2.5 sm:text-base"
              title={`${formatSignedPoints(mcqStake)} if this is right`}
              onClick={() => onChoice(option)}
            >
              {option}
            </Button>
          ))}
        </div>
        <Button
          type="button"
          variant="outline"
          disabled={disabled}
          className="mt-3 h-10 w-full gap-2 text-sm sm:h-11 sm:text-base"
          onClick={onPass}
        >
          <SkipForward className="size-4 sm:size-5" />
          Pass ({ptsLabel(0)})
        </Button>
      </div>
    );
  }

  return (
    <form onSubmit={onSubmit} className="mt-5">
      <Label htmlFor={inputId} className="sr-only">
        Your answer — {typedStake} points if correct
      </Label>
      <div className="relative">
        <StakePill
          points={typedStake}
          level={difficulty}
          stacked
          className="pointer-events-none absolute top-1/2 right-2.5 z-10 -translate-y-1/2 select-none sm:right-3"
        />
        <Input
          ref={inputRef}
          id={inputId}
          value={draft}
          disabled={disabled}
          autoComplete="off"
          autoCapitalize="off"
          spellCheck={false}
          enterKeyHint={draft.trim() ? "done" : "go"}
          placeholder="Type the answer · Enter to pass"
          onChange={(event) => onDraft(event.target.value)}
          aria-describedby={`${inputId}-stake`}
          className="min-h-11! h-auto! bg-white/50 py-2.5 pr-[5.75rem] pl-3.5 text-lg! sm:min-h-12! sm:py-3 sm:pr-[6.5rem] sm:pl-4 sm:text-xl!"
        />
        <span id={`${inputId}-stake`} className="sr-only">
          Level {difficulty}. A correct typed answer scores {typedStake} points.
        </span>
      </div>
      <div className="mt-2.5 flex flex-col gap-2 sm:flex-row">
        <Button type="submit" disabled={disabled} className="h-10 flex-1 gap-2 text-sm sm:h-11 sm:text-base">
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
          disabled={disabled}
          className="h-10 flex-1 gap-2 text-sm sm:h-11 sm:max-w-56 sm:text-base"
          title={`Four answers · ${formatSignedPoints(tierScore(difficulty).mcqCorrect)} if you are right, ${formatSignedPoints(mcqWrong)} if not`}
          onClick={onSwitchToChoices}
        >
          <LayoutGrid className="size-4 sm:size-5" />
          Multichoice ({ptsLabel(mcqStake)})
        </Button>
      </div>
    </form>
  );
}
