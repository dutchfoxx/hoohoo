"use client";

import { useEffect, useRef, useSyncExternalStore, useState } from "react";
import type { Question } from "@/lib/types";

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

function levelsToward(current: number, kind: "too-easy" | "too-hard"): number[] {
  const all = [1, 2, 3, 4, 5];
  return kind === "too-hard" ? all.filter((level) => level < current) : all.filter((level) => level > current);
}

export function QuestionFeedback({
  question,
  onOpenChange,
}: {
  question: Question;
  onOpenChange?: (open: boolean) => void;
}) {
  const saved = useQuestionNotes().find((item) => item.id === question.id);
  const [open, setOpen] = useState<FeedbackKind | null>(null);
  const [mistake, setMistake] = useState("");

  function setPanel(next: FeedbackKind | null) {
    setOpen(next);
    onOpenChange?.(next !== null);
    if (next === "mistake") setMistake(saved?.kind === "mistake" ? (saved.note ?? "") : "");
  }

  function pickLevel(level: number) {
    if (open !== "too-easy" && open !== "too-hard") return;
    remember({
      family: question.family ?? "",
      id: question.id,
      prompt: question.prompt,
      answer: question.answers[0] ?? "",
      category: question.category,
      topic: question.topic,
      difficulty: question.difficulty,
      kind: open,
      suggested: level,
    });
    setPanel(null);
  }

  function saveMistake() {
    const text = mistake.trim();
    if (!text) return;
    remember({
      family: question.family ?? "",
      id: question.id,
      prompt: question.prompt,
      answer: question.answers[0] ?? "",
      category: question.category,
      topic: question.topic,
      difficulty: question.difficulty,
      kind: "mistake",
      note: text,
    });
    setPanel(null);
  }

  const onOpenChangeRef = useRef(onOpenChange);
  useEffect(() => {
    onOpenChangeRef.current = onOpenChange;
  });
  useEffect(() => {
    return () => onOpenChangeRef.current?.(false);
  }, []);

  const suggestions = open === "too-easy" || open === "too-hard" ? levelsToward(question.difficulty, open) : [];

  return (
    <div className="relative min-w-0">
      {open ? (
        <div className="mb-2 w-64 rounded-xl border border-paper-edge bg-paper p-3 text-left shadow-lg">
          {open === "mistake" ? (
            <form
              onSubmit={(event) => {
                event.preventDefault();
                saveMistake();
              }}
            >
              <label htmlFor={`mistake-${question.id}`} className="text-xs text-ink-soft">
                What is wrong?
              </label>
              <textarea
                id={`mistake-${question.id}`}
                value={mistake}
                onChange={(event) => setMistake(event.target.value)}
                rows={3}
                className="mt-1 w-full resize-none rounded-lg border border-paper-edge bg-white/70 px-2 py-1.5 text-sm text-ink"
              />
              <button type="submit" className="mt-2 text-xs text-ink underline-offset-4 hover:underline">
                Save note
              </button>
            </form>
          ) : (
            <div className="flex flex-wrap gap-1.5">
              {suggestions.map((level) => (
                <button
                  key={level}
                  type="button"
                  className="min-h-8 rounded-full border border-paper-edge px-2.5 text-xs text-ink hover:bg-white/70"
                  onClick={() => pickLevel(level)}
                >
                  Level {level}
                </button>
              ))}
            </div>
          )}
        </div>
      ) : null}
      <div className="flex shrink-0 flex-nowrap gap-x-2 text-[0.6875rem] text-ink-soft">
        {question.difficulty < 5 ? (
          <button type="button" className="underline-offset-4 hover:underline" onClick={() => setPanel(open === "too-easy" ? null : "too-easy")}>
            Too easy
          </button>
        ) : null}
        {question.difficulty > 1 ? (
          <button type="button" className="underline-offset-4 hover:underline" onClick={() => setPanel(open === "too-hard" ? null : "too-hard")}>
            Too hard
          </button>
        ) : null}
        <button type="button" className="underline-offset-4 hover:underline" onClick={() => setPanel(open === "mistake" ? null : "mistake")}>
          Mistake
        </button>
        {saved ? <span className="text-moss">noted</span> : null}
      </div>
    </div>
  );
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
