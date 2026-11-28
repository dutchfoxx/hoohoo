"use client";

import { useMemo, useRef, useState } from "react";
import { MapFigure } from "@/components/map-figure";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Slider } from "@/components/ui/slider";
import {
  categoryCounts,
  difficultyBounds,
  exportBasename,
  filterQuestions,
  isFullBank,
  OPEN_FILTERS,
  questionsToCsv,
  questionsToJson,
  topicCounts,
  type BrowseFilters,
} from "@/lib/browse";
import { difficultyLabel, subjectLine } from "@/lib/quiz";
import { GENERAL_CATEGORIES, MAP_TOPICS, MAX_DIFFICULTY, type Question } from "@/lib/types";

const PAGE_SIZE = 20;

const BANDS: { label: string; min: number; max: number }[] = [
  { label: "Gentle", min: 1, max: 2 },
  { label: "Pub", min: 2, max: 3 },
  { label: "Keen", min: 3, max: 4 },
  { label: "Fiendish", min: 4, max: 5 },
  { label: "The lot", min: 1, max: 5 },
];

function numbers(value: number | readonly number[]): number[] {
  return typeof value === "number" ? [value] : [...value];
}

function saveFile(filename: string, contents: string, type: string) {
  const blob = new Blob([contents], { type });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  document.body.append(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}

function bandText(min: number, max: number): string {
  const { low, high } = difficultyBounds(min, max);
  if (low === 1 && high === MAX_DIFFICULTY) return "Any difficulty";
  if (low === high) return `${difficultyLabel(low)} only`;
  return `${difficultyLabel(low)} through ${difficultyLabel(high)}`;
}

function viewLine(count: number, filters: BrowseFilters): string {
  const amount = `${count.toLocaleString("en-GB")} question${count === 1 ? "" : "s"}`;
  if (isFullBank(filters)) return `${amount}, filed by subject.`;
  const { low, high } = difficultyBounds(filters.minDifficulty, filters.maxDifficulty);
  const bits: string[] = [];
  if (filters.category === "Maps" && filters.topic !== "all") bits.push(`Maps · ${filters.topic}`);
  else if (filters.category !== "all") bits.push(filters.category);
  const query = filters.query.trim();
  if (query) bits.push(`matching “${query}”`);
  if (low !== 1 || high !== MAX_DIFFICULTY) bits.push(bandText(low, high).toLowerCase());
  if (bits.length === 0) return `${amount}.`;
  return `${amount} · ${bits.join(" · ")}.`;
}

export function Library({ questions }: { questions: Question[] }) {
  const [filters, setFilters] = useState<BrowseFilters>(OPEN_FILTERS);
  const [showAnswers, setShowAnswers] = useState(true);
  const [page, setPage] = useState(0);
  const cardsRef = useRef<HTMLHeadingElement>(null);

  const matched = useMemo(() => filterQuestions(questions, filters), [questions, filters]);
  const counts = useMemo(
    () =>
      categoryCounts(questions, {
        query: filters.query,
        minDifficulty: filters.minDifficulty,
        maxDifficulty: filters.maxDifficulty,
      }),
    [questions, filters.query, filters.minDifficulty, filters.maxDifficulty],
  );
  const full = isFullBank(filters);
  const totalInView = matched.length;
  const pageCount = Math.max(1, Math.ceil(totalInView / PAGE_SIZE));
  const safePage = Math.min(page, pageCount - 1);
  const visible = matched.slice(safePage * PAGE_SIZE, (safePage + 1) * PAGE_SIZE);
  const maps = useMemo(
    () =>
      topicCounts(questions, {
        query: filters.query,
        minDifficulty: filters.minDifficulty,
        maxDifficulty: filters.maxDifficulty,
      }),
    [questions, filters.query, filters.minDifficulty, filters.maxDifficulty],
  );
  const { low, high } = difficultyBounds(filters.minDifficulty, filters.maxDifficulty);
  const matchCount = GENERAL_CATEGORIES.reduce((sum, category) => sum + counts[category], 0);

  function patch(next: Partial<BrowseFilters>) {
    setFilters((current) => ({ ...current, ...next }));
    setPage(0);
  }

  function turnPage(next: number) {
    setPage(next);
    cardsRef.current?.scrollIntoView({ block: "start" });
  }

  function download(list: Question[], filtersForName: BrowseFilters, kind: "json" | "csv") {
    const base = exportBasename(filtersForName);
    if (kind === "json") {
      saveFile(`${base}.json`, questionsToJson(list), "application/json");
      return;
    }
    saveFile(`${base}.csv`, questionsToCsv(list), "text/csv");
  }

  const headline = viewLine(totalInView, filters);

  return (
    <div className="flex flex-col gap-4">
      <section className="board rounded-sm px-5 py-6 sm:px-7">
        <p className="text-xs tracking-[0.28em] text-brass uppercase">The bank</p>
        <h2 className="font-display mt-2 text-3xl leading-snug text-chalk sm:text-4xl">All questions</h2>
        <p className="font-display mt-3 text-2xl leading-snug text-chalk">{headline}</p>
        <p className="mt-2 max-w-xl text-sm leading-relaxed text-chalk/75">
          Easiest first. Download the questions in this view, or the whole bank, as JSON or a
          spreadsheet.
        </p>
      </section>

      <section className="paper rounded-2xl p-5 sm:p-7">
        <div className="flex items-baseline justify-between gap-3">
          <h3 className="font-display text-2xl text-ink">Maps</h3>
          {full ? null : (
            <button
              type="button"
              className="text-sm text-ink-soft underline-offset-4 hover:underline"
              onClick={() => {
                setFilters(OPEN_FILTERS);
                setPage(0);
              }}
            >
              Clear
            </button>
          )}
        </div>
        <div className="mt-4 flex flex-wrap gap-2">
          <SubjectChip
            label={`All maps · ${counts.Maps.toLocaleString("en-GB")}`}
            pressed={filters.category === "Maps" && filters.topic === "all"}
            onClick={() => patch({ category: "Maps", topic: "all" })}
          />
          {MAP_TOPICS.map((topic) => (
            <SubjectChip
              key={topic}
              label={`${topic} · ${maps[topic].toLocaleString("en-GB")}`}
              pressed={filters.category === "Maps" && filters.topic === topic}
              onClick={() => patch({ category: "Maps", topic })}
            />
          ))}
        </div>

        <div className="mt-8 flex items-baseline justify-between gap-3">
          <h3 className="font-display text-2xl text-ink">General</h3>
        </div>
        <div className="mt-4 flex flex-wrap gap-2">
          <SubjectChip
            label={`All · ${matchCount.toLocaleString("en-GB")}`}
            pressed={filters.category === "all"}
            onClick={() => patch({ category: "all", topic: "all" })}
          />
          {GENERAL_CATEGORIES.map((category) => (
            <SubjectChip
              key={category}
              label={`${category} · ${counts[category].toLocaleString("en-GB")}`}
              pressed={filters.category === category}
              onClick={() => patch({ category, topic: "all" })}
            />
          ))}
        </div>

        <div className="mt-8">
          <Label htmlFor="question-search" className="font-display text-2xl text-ink">
            Search
          </Label>
          <Input
            id="question-search"
            value={filters.query}
            autoComplete="off"
            autoCapitalize="off"
            spellCheck={false}
            placeholder="A prompt, an answer, a note"
            onChange={(event) => patch({ query: event.target.value })}
            className="mt-4 h-12 bg-white/50 px-4 text-base md:text-base"
          />
        </div>

        <div className="mt-8">
          <div className="flex items-baseline justify-between gap-3">
            <Label className="font-display text-2xl text-ink">Difficulty</Label>
            <p className="text-right text-sm text-ink-soft">
              {low === high ? low : `${low}–${high}`} · {bandText(low, high)}
            </p>
          </div>
          <Slider
            min={1}
            max={MAX_DIFFICULTY}
            step={1}
            minStepsBetweenValues={0}
            value={[low, high]}
            onValueChange={(value) => {
              const [minDifficulty, maxDifficulty] = numbers(value);
              if (minDifficulty && maxDifficulty) patch({ minDifficulty, maxDifficulty });
            }}
            className="mt-4"
            aria-label="Difficulty range"
          />
          <div className="mt-4 flex justify-between text-xs text-ink-soft">
            <span>1 Opening</span>
            <span>5 Wipeout</span>
          </div>
          <div className="mt-3 flex flex-wrap gap-2">
            {BANDS.map((band) => {
              const on = low === band.min && high === band.max;
              return (
                <button
                  key={band.label}
                  type="button"
                  aria-pressed={on}
                  onClick={() => patch({ minDifficulty: band.min, maxDifficulty: band.max })}
                  className={`min-h-10 rounded-full border px-3 text-sm ${
                    on ? "border-ink bg-ink text-paper" : "border-paper-edge text-ink-soft"
                  }`}
                >
                  {band.label}
                </button>
              );
            })}
          </div>
        </div>

        <div className="mt-8 flex flex-col gap-2 sm:flex-row">
          <Button
            type="button"
            className="h-12 flex-1 text-base"
            disabled={totalInView === 0}
            onClick={() => download(matched, filters, "json")}
          >
            Download JSON
          </Button>
          <Button
            type="button"
            variant="outline"
            className="h-12 flex-1 text-base"
            disabled={totalInView === 0}
            onClick={() => download(matched, filters, "csv")}
          >
            Download CSV
          </Button>
        </div>
        <p className="mt-3 text-sm text-ink-soft">
          {totalInView === 0
            ? "Nothing to download in this view."
            : `${totalInView.toLocaleString("en-GB")} question${totalInView === 1 ? "" : "s"} in the file, including the ones on other pages.`}
          {full ? null : (
            <>
              {" "}
              <button
                type="button"
                className="text-ink underline-offset-4 hover:underline"
                onClick={() => download(filterQuestions(questions, OPEN_FILTERS), OPEN_FILTERS, "json")}
              >
                Download every question as JSON
              </button>
            </>
          )}
        </p>

        <div className="mt-8 flex items-center justify-between gap-3">
          <h3 ref={cardsRef} className="font-display scroll-mt-6 text-2xl text-ink">
            The questions
          </h3>
          <button
            type="button"
            aria-pressed={showAnswers}
            onClick={() => setShowAnswers((current) => !current)}
            className={`min-h-10 rounded-full border px-3 text-sm ${
              showAnswers ? "border-ink bg-ink text-paper" : "border-paper-edge text-ink-soft"
            }`}
          >
            {showAnswers ? "Answers on" : "Answers off"}
          </button>
        </div>

        {totalInView === 0 ? (
          <p className="mt-4 text-sm text-ink-soft">No questions in that mix. Clear the search or widen the difficulty.</p>
        ) : (
          <>
            <Pager page={safePage} pageCount={pageCount} total={totalInView} onPage={turnPage} />
            <ol className="mt-2 divide-y divide-paper-edge">
              {visible.map((question, index) => {
                const previous = visible[index - 1];
                const heading = !previous || subjectLine(previous) !== subjectLine(question);
                return (
                  <li key={question.id} className="py-4">
                    {heading ? (
                      <h4 className="font-display mb-2 text-xl text-ink">{subjectLine(question)}</h4>
                    ) : null}
                    <Card question={question} showAnswers={showAnswers} />
                  </li>
                );
              })}
            </ol>
            <Pager page={safePage} pageCount={pageCount} total={totalInView} onPage={turnPage} />
          </>
        )}
      </section>
    </div>
  );
}

function SubjectChip({
  label,
  pressed,
  onClick,
}: {
  label: string;
  pressed: boolean;
  onClick: () => void;
}) {
  return (
    <button
      type="button"
      aria-pressed={pressed}
      onClick={onClick}
      className={`min-h-11 rounded-full border px-3.5 text-sm transition-colors ${
        pressed
          ? "border-ink bg-ink text-paper"
          : "border-paper-edge bg-white/40 text-ink-soft hover:border-brass-deep"
      }`}
    >
      {label}
    </button>
  );
}

function Card({ question, showAnswers }: { question: Question; showAnswers: boolean }) {
  const [canonical, ...rest] = question.answers;
  return (
    <div>
      <p className="text-xs tracking-[0.16em] text-brass-deep uppercase">
        {difficultyLabel(question.difficulty)} · {question.kind}
      </p>
      <p className="mt-1 text-ink">{question.prompt}</p>
      {question.image ? <MapFigure src={question.image} alt={question.imageAlt} compact /> : null}
      {showAnswers ? (
        <>
          <p className="mt-1 text-sm text-moss">{canonical}</p>
          {rest.length > 0 ? (
            <p className="mt-1 text-sm text-ink-soft">Also fair: {rest.join(", ")}.</p>
          ) : null}
          {question.note ? <p className="mt-2 text-sm leading-relaxed text-ink-soft">{question.note}</p> : null}
        </>
      ) : null}
    </div>
  );
}

function Pager({
  page,
  pageCount,
  total,
  onPage,
}: {
  page: number;
  pageCount: number;
  total: number;
  onPage: (page: number) => void;
}) {
  if (pageCount <= 1) return null;
  const start = page * PAGE_SIZE + 1;
  const end = Math.min((page + 1) * PAGE_SIZE, total);
  return (
    <div className="mt-4 flex items-center justify-between gap-3">
      <Button
        type="button"
        variant="outline"
        className="h-10 px-3"
        disabled={page === 0}
        onClick={() => onPage(page - 1)}
      >
        Previous
      </Button>
      <p className="text-center text-sm text-ink-soft">
        {start.toLocaleString("en-GB")}–{end.toLocaleString("en-GB")} of {total.toLocaleString("en-GB")}
      </p>
      <Button
        type="button"
        variant="outline"
        className="h-10 px-3"
        disabled={page + 1 >= pageCount}
        onClick={() => onPage(page + 1)}
      >
        Next
      </Button>
    </div>
  );
}
