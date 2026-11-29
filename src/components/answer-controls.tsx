"use client";

import { type FormEvent, type Ref } from "react";
import { Keyboard, LayoutGrid, SendHorizontal, SkipForward } from "lucide-react";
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
  onSwitchToType,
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
  onSwitchToType?: () => void;
  onType: () => void;
  onChoice: (option: string) => void;
  onPass: () => void;
  disabled?: boolean;
  inputRef?: Ref<HTMLInputElement>;
  inputId?: string;
}) {
  const typed = answerMode !== "choice";
  const hasDraft = Boolean(draft.trim());
  const typedStake = stakePoints(difficulty, "type");
  const mcqStake = stakePoints(difficulty, "choice");
  const mcqWrong = tierScore(difficulty).mcqWrong;
  const stake = typed ? typedStake : mcqStake;

  function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (disabled || !typed) return;
    if (hasDraft) onType();
    else onPass();
  }

  return (
    <form className={`answer-shell${typed ? " is-type" : " is-choice"}`} onSubmit={onSubmit}>
      <Label htmlFor={inputId} className="sr-only">
        Your answer — {typedStake} points if typed, {mcqStake} if you pick from four
      </Label>
      <div className="answer-shell-stage">
        <StakePill
          points={stake}
          level={difficulty}
          stacked
          className="answer-shell-stake pointer-events-none select-none"
        />
        <div
          className={`answer-pane${typed ? " is-open" : ""}`}
          aria-hidden={!typed}
          inert={!typed ? true : undefined}
        >
          <div className="answer-pane-clip">
            <div className="answer-pane-inner">
              <input
                ref={inputRef}
                id={inputId}
                value={draft}
                disabled={disabled || !typed}
                autoComplete="off"
                autoCapitalize="off"
                spellCheck={false}
                enterKeyHint={hasDraft ? "done" : "go"}
                placeholder="Type the answer · Enter to pass"
                onChange={(event) => onDraft(event.target.value)}
                aria-describedby={`${inputId}-stake`}
                className="answer-shell-input"
              />
            </div>
          </div>
        </div>
        <div
          className={`answer-pane${typed ? "" : " is-open"}`}
          aria-hidden={typed}
          inert={typed ? true : undefined}
        >
          <div className="answer-pane-clip">
            <div className="answer-pane-inner">
              <div className="answer-shell-choices" role="listbox" aria-label="Four answers">
                {choiceOptions.map((option) => (
                  <button
                    key={option}
                    type="button"
                    role="option"
                    disabled={disabled || typed}
                    title={`${formatSignedPoints(mcqStake)} if this is right${
                      mcqWrong < 0 ? `, ${formatSignedPoints(mcqWrong)} if not` : ""
                    }`}
                    onClick={() => onChoice(option)}
                  >
                    {option}
                  </button>
                ))}
              </div>
            </div>
          </div>
        </div>
      </div>
      <span id={`${inputId}-stake`} className="sr-only">
        Level {difficulty}. {typed
          ? `A correct typed answer scores ${typedStake} points.`
          : `A correct pick scores ${mcqStake} points.${mcqWrong < 0 ? ` A wrong pick scores ${mcqWrong}.` : ""}`}
      </span>
      <div className="answer-shell-bar">
        <button
          type={typed && hasDraft ? "submit" : "button"}
          disabled={disabled}
          className={typed && hasDraft ? "is-primary" : undefined}
          onClick={typed && hasDraft ? undefined : onPass}
        >
          {typed && hasDraft ? (
            <SendHorizontal aria-hidden className="size-4" strokeWidth={1.85} />
          ) : (
            <SkipForward aria-hidden className="size-4" strokeWidth={1.85} />
          )}
          {typed && hasDraft ? `Answer (${ptsLabel(typedStake)})` : `Pass (${ptsLabel(0)})`}
        </button>
        {typed ? (
          <button
            type="button"
            disabled={disabled}
            title={`Four answers · ${formatSignedPoints(mcqStake)} if you are right${
              mcqWrong < 0 ? `, ${formatSignedPoints(mcqWrong)} if not` : ""
            }`}
            onClick={onSwitchToChoices}
          >
            <LayoutGrid aria-hidden className="size-4" strokeWidth={1.85} />
            Four choices ({ptsLabel(mcqStake)})
          </button>
        ) : (
          <button type="button" disabled={disabled || !onSwitchToType} onClick={onSwitchToType}>
            <Keyboard aria-hidden className="size-4" strokeWidth={1.85} />
            Type it
          </button>
        )}
      </div>
    </form>
  );
}
