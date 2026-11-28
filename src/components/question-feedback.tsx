"use client";

import { useEffect, useRef, useSyncExternalStore, useState } from "react";
import { MAX_DIFFICULTY, type Question } from "@/lib/types";

export type FeedbackKind = "too-easy" | "too-hard" | "mistake";

export type QuestionNote = {
  family: string;
  id: string;
  prompt: string;
  answer: string;
  category: string;
  topic?: string;
  difficulty: number;
  kind: FeedbackKind;
  suggested?: number;
  note?: string;
};

let notes: QuestionNote[] = [];
const listeners = new Set<() => void>();

function emit() {
  for (const listener of listeners) listener();
}

function subscribe(listener: () => void) {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

function snapshot() {
  return notes;
}

function remember(note: QuestionNote) {
  notes = [...notes.filter((item) => item.id !== note.id), note];
  emit();
}

export function useQuestionNotes(): QuestionNote[] {
  return useSyncExternalStore(subscribe, snapshot, () => notes);
}

export function kindForSuggested(current: number, suggested: number): "too-easy" | "too-hard" {
  return suggested > current ? "too-easy" : "too-hard";
}

export function feedbackText(items: QuestionNote[]): string {
  const lines = [
    "Snug question feedback",
    'Apply these recalibrations. Difficulty is 1–5. "mistake" is a content error to fix.',
  ];
  for (const item of items) {
    lines.push(`- family: ${item.family || item.id}`);
    lines.push(`  id: ${item.id}`);
    lines.push(`  prompt: ${item.prompt}`);
    lines.push(`  answer: ${item.answer}`);
    lines.push(`  category: ${item.category}`);
    if (item.topic) lines.push(`  topic: ${item.topic}`);
    lines.push(`  difficulty: ${item.difficulty}`);
    if (item.kind === "mistake") {
      lines.push(`  mistake: ${item.note?.trim() || "(no note)"}`);
    } else if (item.kind === "too-easy") {
      lines.push(`  too easy, should be: ${item.suggested ?? "?"}`);
    } else {
      lines.push(`  too hard, should be: ${item.suggested ?? "?"}`);
    }
  }
  return lines.join("\n");
}

function baseNote(question: Question): Omit<QuestionNote, "kind" | "suggested" | "note"> {
  return {
    family: question.family ?? "",
    id: question.id,
    prompt: question.prompt,
    answer: question.answers[0] ?? "",
    category: question.category,
    topic: question.topic,
    difficulty: question.difficulty,
  };
}

export function DifficultyNote({
  question,
  onOpenChange,
}: {
  question: Question;
  onOpenChange?: (open: boolean) => void;
}) {
  const saved = useQuestionNotes().find((item) => item.id === question.id);
  const [mistakeOpen, setMistakeOpen] = useState(false);
  const [mistake, setMistake] = useState("");

  function setOpen(open: boolean) {
    setMistakeOpen(open);
    onOpenChange?.(open);
    if (open) setMistake(saved?.kind === "mistake" ? (saved.note ?? "") : "");
  }

  function pickLevel(level: number) {
    if (level === question.difficulty) {
      notes = notes.filter((item) => item.id !== question.id);
      emit();
      if (mistakeOpen) setOpen(false);
      return;
    }
    remember({
      ...baseNote(question),
      kind: kindForSuggested(question.difficulty, level),
      suggested: level,
    });
    if (mistakeOpen) setOpen(false);
  }

  function saveMistake() {
    const text = mistake.trim();
    if (!text) return;
    remember({
      ...baseNote(question),
      kind: "mistake",
      note: text,
    });
    setOpen(false);
  }

  const onOpenChangeRef = useRef(onOpenChange);
  useEffect(() => {
    onOpenChangeRef.current = onOpenChange;
  });
  useEffect(() => {
    return () => onOpenChangeRef.current?.(false);
  }, []);

  const current = Math.min(MAX_DIFFICULTY, Math.max(1, Math.round(question.difficulty)));
  const levels = Array.from({ length: MAX_DIFFICULTY }, (_, index) => index + 1);
  const override =
    saved?.kind !== "mistake" && saved?.suggested != null ? saved.suggested : null;
  const selectedLevel = override ?? current;

  return (
    <div className="flex flex-col items-center">
      {mistakeOpen ? (
        <form
          className="mb-2 w-full max-w-xs text-left"
          onSubmit={(event) => {
            event.preventDefault();
            saveMistake();
          }}
        >
          <label htmlFor={`mistake-${question.id}`} className="text-[0.65rem] text-ink-soft">
            What is wrong?
          </label>
          <textarea
            id={`mistake-${question.id}`}
            value={mistake}
            onChange={(event) => setMistake(event.target.value)}
            rows={2}
            className="mt-1 w-full resize-none rounded-lg border border-paper-edge bg-white/70 px-2 py-1.5 text-sm text-ink"
          />
          <button type="submit" className="mt-1.5 text-[0.65rem] text-ink underline-offset-4 hover:underline">
            Save note
          </button>
        </form>
      ) : null}
      <p className="mb-1 text-center text-[0.6rem] font-medium tracking-[0.12em] text-ink-soft uppercase">
        This question was level {current}
      </p>
      <div
        className="flex flex-wrap items-center justify-center gap-1.5"
        role="group"
        aria-label={`This question was level ${current}. Tap another level if it should have been different.`}
      >
        {levels.map((level) => {
          const active = level === selectedLevel && saved?.kind !== "mistake";
          const prefill = level === current && override === null;
          const state = active ? (prefill ? "is-prefill" : "is-on") : "";
          return (
            <button
              key={level}
              type="button"
              aria-pressed={active}
              aria-current={prefill && active ? "true" : undefined}
              aria-label={
                level === current
                  ? `Level ${level}, as dealt`
                  : `Should have been level ${level}`
              }
              className={`level-dot ${state}`}
              onClick={() => pickLevel(level)}
            >
              {level}
            </button>
          );
        })}
        <button
          type="button"
          aria-pressed={mistakeOpen || saved?.kind === "mistake"}
          aria-label="Report a mistake"
          className={`level-dot level-dot-wide ${mistakeOpen || saved?.kind === "mistake" ? "is-on" : ""}`}
          onClick={() => setOpen(!mistakeOpen)}
        >
          Mistake
        </button>
      </div>
    </div>
  );
}

export function QuestionFeedback({
  question,
  onOpenChange,
}: {
  question: Question;
  onOpenChange?: (open: boolean) => void;
}) {
  return <DifficultyNote question={question} onOpenChange={onOpenChange} />;
}

export function CopyFeedbackButton() {
  const items = useQuestionNotes();
  const [copied, setCopied] = useState(false);
  if (items.length === 0) return null;
  return (
    <button
      type="button"
      className="min-h-9 rounded-full border border-paper-edge px-2.5 text-xs text-ink-soft hover:text-ink sm:text-sm"
      onClick={() => {
        const text = feedbackText(items);
        void navigator.clipboard.writeText(text).then(() => {
          setCopied(true);
          window.setTimeout(() => setCopied(false), 1600);
        });
      }}
    >
      {copied ? "Copied" : "Copy feedback"}
    </button>
  );
}
