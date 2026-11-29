"use client";

import { useState, type FormEvent, type Ref } from "react";
import { Check, CircleSlash, LayoutGrid, Palette, SendHorizontal, User } from "lucide-react";
import { Label } from "@/components/ui/label";
import {
  encodeDualLock,
  overallLockMode,
  shuffleFieldChoices,
  type FieldLock,
} from "@/lib/answers";
import {
  fieldStakePoints,
  formatPoints,
  formatSignedPoints,
  stakeColorTier,
  stakePoints,
  tierScore,
} from "@/lib/scoring";
import type { AnswerFieldIcon } from "@/lib/types";

const FULL_JACKPOT = stakePoints(5, "type");

function ptsLabel(value: number): string {
  return `${formatPoints(value)} pts`;
}

function stakePillClass(points: number, jackpotPoints: number): string {
  const tier = stakeColorTier(points);
  const jackpot = points === jackpotPoints ? " stake-pill-jackpot" : "";
  return `stake-pill stake-pill-compact stake-pill-${tier}${jackpot}`;
}

export function StakePill({
  points,
  level,
  stacked = false,
  hidden = false,
  className = "",
  jackpotPoints = FULL_JACKPOT,
}: {
  points: number;
  level?: number;
  stacked?: boolean;
  hidden?: boolean;
  className?: string;
  jackpotPoints?: number;
}) {
  if (hidden) {
    return (
      <span className={`stake-pill stake-pill-compact stake-pill-hidden ${className}`}>
        Hidden points
      </span>
    );
  }
  const label = points > 0 ? `${formatSignedPoints(points)} pts` : "0 pts";
  if (stacked && level != null) {
    return (
      <span className={`${stakePillClass(points, jackpotPoints)} stake-pill-stack tabular-nums ${className}`}>
        <span className="stake-pill-level">Level {level}</span>
        <span className="stake-pill-points">{label}</span>
      </span>
    );
  }
  return (
    <span className={`${stakePillClass(points, jackpotPoints)} tabular-nums ${className}`}>{label}</span>
  );
}

export type DualFieldView = {
  key: string;
  label: string;
  icon?: AnswerFieldIcon;
  choices: string[];
};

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
  hiddenStake = false,
  inputRef,
  inputId = "answer",
  fieldCount = 1,
  placeholder = "Type the answer · Enter to pass",
  locked = false,
  lockedText = "",
  icon,
  fieldLabel,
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
  hiddenStake?: boolean;
  inputRef?: Ref<HTMLInputElement>;
  inputId?: string;
  fieldCount?: number;
  placeholder?: string;
  locked?: boolean;
  lockedText?: string;
  icon?: AnswerFieldIcon;
  fieldLabel?: string;
}) {
  const typed = answerMode !== "choice";
  const hasDraft = Boolean(draft.trim());
  const count = Math.max(1, fieldCount);
  const typedStake = fieldStakePoints(difficulty, "type", count);
  const mcqStake = fieldStakePoints(difficulty, "choice", count);
  const mcqWrong = Math.round(tierScore(difficulty).mcqWrong / count);
  const jackpotPoints = fieldStakePoints(5, "type", count);
  const stake = typed ? typedStake : mcqStake;

  function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (disabled || locked || !typed) return;
    if (hasDraft) onType();
    else onPass();
  }

  if (locked) {
    return (
      <div className={`answer-shell is-type is-locked${icon ? " has-field-icon" : ""}`}>
        <div className="answer-shell-stage">
          <StakePill
            points={stake}
            level={difficulty}
            stacked
            hidden={hiddenStake}
            jackpotPoints={jackpotPoints}
            className="answer-shell-stake pointer-events-none select-none"
          />
          <div className="answer-shell-typed">
            <FieldIcon icon={icon} />
            <p className="answer-shell-input">{lockedText.trim() ? lockedText : "Passed"}</p>
          </div>
        </div>
        <div className="answer-shell-bar">
          <button type="button" disabled>
            <Check aria-hidden className="size-4" strokeWidth={1.85} />
            Locked
          </button>
        </div>
      </div>
    );
  }

  return (
    <form
      className={`answer-shell${typed ? " is-type" : " is-choice"}${typed && icon ? " has-field-icon" : ""}`}
      onSubmit={onSubmit}
    >
      <Label htmlFor={inputId} className="sr-only">
        {fieldLabel ? `${fieldLabel}. ` : ""}
        {hiddenStake
          ? "Your answer — points are hidden until you lock in"
          : `Your answer — ${typedStake} points if typed, ${mcqStake} if you pick from four`}
      </Label>
      <div className="answer-shell-stage">
        <StakePill
          points={stake}
          level={difficulty}
          stacked
          hidden={hiddenStake}
          jackpotPoints={jackpotPoints}
          className="answer-shell-stake pointer-events-none select-none"
        />
        <div
          className={`answer-pane${typed ? " is-open" : ""}`}
          aria-hidden={!typed}
          inert={!typed ? true : undefined}
        >
          <div className="answer-pane-clip">
            <div className="answer-pane-inner">
              <div className="answer-shell-typed">
                <FieldIcon icon={icon} />
                <input
                  ref={inputRef}
                  id={inputId}
                  value={draft}
                  disabled={disabled || !typed}
                  autoComplete="off"
                  autoCapitalize="off"
                  spellCheck={false}
                  enterKeyHint={hasDraft ? "done" : "go"}
                  placeholder={placeholder}
                  onChange={(event) => onDraft(event.target.value)}
                  aria-describedby={`${inputId}-stake`}
                  className="answer-shell-input"
                />
              </div>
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
                    title={
                      hiddenStake
                        ? undefined
                        : `${formatSignedPoints(mcqStake)} if this is right${
                            mcqWrong < 0 ? `, ${formatSignedPoints(mcqWrong)} if not` : ""
                          }`
                    }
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
        {hiddenStake
          ? "Points for this language are hidden so the difficulty cannot give the answer away."
          : `Level ${difficulty}. ${
              typed
                ? `A correct typed answer scores ${typedStake} points.`
                : `A correct pick scores ${mcqStake} points.${mcqWrong < 0 ? ` A wrong pick scores ${mcqWrong}.` : ""}`
            }`}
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
            <CircleSlash aria-hidden className="size-4" strokeWidth={1.85} />
          )}
          {typed && hasDraft
            ? hiddenStake
              ? "Answer"
              : `Answer (${ptsLabel(typedStake)})`
            : hiddenStake
              ? "Pass"
              : `Pass (${ptsLabel(0)})`}
        </button>
        {typed ? (
          <button
            type="button"
            disabled={disabled}
            title={
              hiddenStake
                ? "Four answers"
                : `Four answers · ${formatSignedPoints(mcqStake)} if you are right${
                    mcqWrong < 0 ? `, ${formatSignedPoints(mcqWrong)} if not` : ""
                  }`
            }
            onClick={onSwitchToChoices}
          >
            <LayoutGrid aria-hidden className="size-4" strokeWidth={1.85} />
            {hiddenStake ? "Four choices" : `Four choices (${ptsLabel(mcqStake)})`}
          </button>
        ) : null}
      </div>
    </form>
  );
}

function fieldIconHint(icon?: AnswerFieldIcon): string | undefined {
  if (icon === "artist") return "Artist";
  if (icon === "frame") return "Art piece";
  return undefined;
}

function FieldIcon({ icon }: { icon?: AnswerFieldIcon }) {
  if (!icon) return null;
  const hint = fieldIconHint(icon);
  const mark =
    icon === "artist" ? (
      <User aria-hidden className="size-4" strokeWidth={1.85} />
    ) : (
      <Palette aria-hidden className="size-4" strokeWidth={1.85} />
    );
  return (
    <span className="answer-shell-field-mark pointer-events-none select-none">
      {hint ? <span className="answer-shell-field-hint">{hint}</span> : null}
      <span className="answer-shell-field-icon">{mark}</span>
    </span>
  );
}

function fieldPlaceholder(field: DualFieldView): string {
  if (field.key === "title") return "Type the art piece · Enter to pass";
  if (field.key === "artist") return "Type the artist · Enter to pass";
  return `Type ${field.label.toLowerCase()} · Enter to pass`;
}

export function DoubleAnswerControls({
  difficulty,
  fields,
  disabled = false,
  onComplete,
}: {
  difficulty: number;
  fields: DualFieldView[];
  disabled?: boolean;
  onComplete: (locks: FieldLock[]) => void;
}) {
  const [drafts, setDrafts] = useState<Record<string, string>>({});
  const [modes, setModes] = useState<Record<string, "type" | "choice">>({});
  const [options, setOptions] = useState<Record<string, string[]>>({});
  const [locks, setLocks] = useState<FieldLock[]>([]);

  function lockedFor(key: string): FieldLock | undefined {
    return locks.find((lock) => lock.key === key);
  }

  function commit(lock: FieldLock) {
    if (disabled || lockedFor(lock.key)) return;
    const next = [...locks.filter((entry) => entry.key !== lock.key), lock];
    setLocks(next);
    if (fields.every((field) => next.some((entry) => entry.key === field.key))) {
      const ordered = fields.map((field) => next.find((entry) => entry.key === field.key)!);
      onComplete(ordered);
      return;
    }
    const remaining = fields.find((field) => !next.some((entry) => entry.key === field.key));
    if (remaining) {
      queueMicrotask(() => document.getElementById(`answer-${remaining.key}`)?.focus());
    }
  }

  return (
    <div className="answer-fields">
      {fields.map((field) => {
        const lock = lockedFor(field.key);
        const mode = modes[field.key] === "choice" ? "choice" : "type";
        return (
          <AnswerControls
            key={field.key}
            difficulty={difficulty}
            fieldCount={fields.length}
            draft={drafts[field.key] ?? ""}
            onDraft={(value) => setDrafts((current) => ({ ...current, [field.key]: value }))}
            answerMode={mode}
            choiceOptions={options[field.key] ?? field.choices}
            onSwitchToChoices={() => {
              setModes((current) => ({ ...current, [field.key]: "choice" }));
              setOptions((current) => ({
                ...current,
                [field.key]: current[field.key] ?? shuffleFieldChoices(field),
              }));
              setDrafts((current) => ({ ...current, [field.key]: "" }));
            }}
            onType={() =>
              commit({ key: field.key, input: (drafts[field.key] ?? "").trim(), mode: "type" })
            }
            onChoice={(option) => commit({ key: field.key, input: option, mode: "choice" })}
            onPass={() => commit({ key: field.key, input: "", mode: mode === "choice" ? "choice" : "type" })}
            disabled={disabled}
            inputId={`answer-${field.key}`}
            placeholder={fieldPlaceholder(field)}
            locked={Boolean(lock)}
            lockedText={lock?.input ?? ""}
            icon={field.key === "artist" ? "artist" : "frame"}
            fieldLabel={field.label}
          />
        );
      })}
    </div>
  );
}

export function lockDualAnswer(locks: FieldLock[]): { input: string; mode: "type" | "choice" } {
  const mode = overallLockMode(locks);
  return {
    input: encodeDualLock(locks),
    mode: mode === "choice" ? "choice" : "type",
  };
}
