# The Snug — full product brief for AI analysis

You are an expert analyst (product, game design, UX, pedagogy, engineering, content quality, accessibility, and competitive positioning). Your job is to study **The Snug** using only this document unless the user also gives you repository access. Produce a structured, multi-level analysis: do not summarise superficially; reason about trade-offs, risks, gaps, and opportunities at every layer listed in **Your deliverable** at the end.

---

## 1. What it is (one paragraph)

**The Snug** is a web-based **pub quiz** played in the browser. The player **types answers** (not tap-to-select by default). The aesthetic evokes a British/Irish pub quiz night: dark “baize” background, cream “paper” question cards, brass accents, chalkboard scoreboard, and copy with dry humour (“The bar is buying”, “Have a crisp”). Content spans **General knowledge** (16 subjects), **Images** (picture clues), and **Maps** (unlabelled Natural Earth cartography). Difficulty runs **Level 1–5**. After each question the player sees whether they were right, the canonical answer, and a **Fun fact** note. The product is a Next.js 16 single-page client application with no backend: the entire question bank ships as static JSON.

---

## 2. Player experience and flows

### 2.1 Screens

There are three screens, all rendered in one React component tree (`Quiz`):

1. **Start** — Configure the round, then start.
2. **Play** — One question at a time on a “paper” card with progress bar.
3. **Results** — Total score, flavour line, replay with same settings, change mix, and **Review** (optionally “Missed only”).

A **Home** control returns to Start from Play or Results without losing saved preferences.

### 2.2 Start screen configuration

| Control | Behaviour |
|--------|-----------|
| **Mode** | **Single** (functional) or **Multiplayer** (UI only; play remains single-player) |
| **General** | Toggle any of 16 categories (Geography, History, Treaties, Science, Nature, Literature, Film & Television, Music, Art, Sports, Food & Drink, Language, Mythology, Technology, Mathematics, Miscellaneous) |
| **Images** | Sub-topics: People, Landmarks, Flags, Art |
| **Maps** | Sub-topics: Countries, Outlines, Capitals, Rivers, Lakes |
| **Difficulty** | Dual-handle slider: min/max Level 1–5 (default band 2–3) |
| **Start** | Deals a round; button text adapts if the filtered pool is smaller than requested count |
| **Round options** (`…`) | Question count 1–50 (presets 5/10/15/20/30); per-question timer Off / 5s / 10s |

Settings persist in `localStorage` under key `the-snug-v5`.

### 2.3 Play screen

Each card shows:

- Question number, subject line (category or `Maps · Capitals`), difficulty label, **stake** (points on offer), optional countdown, live **score** with animated delta.
- Prompt text (always a question ending in `?` in the bank).
- Optional **image** (Images or Maps).
- **Type** mode (default): large text field; **Enter** submits answer; empty submit = **Pass** (0 points).
- **Multichoice**: four authored options shuffled; wrong pick can **lose** points.
- After grading: verdict colour (moss = correct, brass = close/time, claret = wrong), canonical answer, Fun fact, **Next** / **See the scores**.

**Streak**: “N in a row” shown when timer is off and streak ≥ 2.

**Timer**: If enabled, expiry marks the card as `timed` (0 points) without requiring Pass.

**Keyboard**: After reveal, Enter advances (handled at capture phase because the input is read-only).

### 2.4 Results screen

- **Board** panel: earned / maximum possible points (maximum assumes typed correct on every card).
- Verdict copy from `scoreLine()` based on ratio (e.g. 100% → “Full marks. The bar is buying.”).
- Review list repeats prompt, image, outcome, answer, Fun fact.

### 2.5 Language menu

Header shows a language popover: **English** active; French and Greek shown **disabled** (future i18n placeholder).

---

## 3. Content model

### 3.1 Scale (built bank)

Approximately **1,633 questions** in `src/data/questions.json`:

| Bucket | Count (approx.) |
|--------|-----------------|
| Maps | 784 |
| Images | 160 |
| Each General category | 40–44 |
| **Total General (excl. Images/Maps)** | ~849 |

Build validates minimums: ≥500 general, ≥33 per general category, ≥32 images (≥8 per image topic), ≥400 maps (≥8 per map topic), ≥2 questions per category per difficulty level, every question has a **note**, Images/Maps require **image**, exactly **4 choices** with `choices[0]` = canonical answer.

### 3.2 Question record (schema)

```typescript
{
  id: string;                    // stable id (often from family hash)
  category: Category;              // General name, or "Images", or "Maps"
  difficulty: 1 | 2 | 3 | 4 | 5;
  prompt: string;                // must end with "?"
  answers: string[];             // [0] canonical; rest aliases
  choices: string[4];              // MCQ options; first is correct
  kind: "text" | "name" | "place" | "year" | "number" | "formula" | "short";
  note: string;                    // Fun fact (required)
  family?: string;                 // dedupes inverse/same-fact pairs in dealing
  subtype?: string;                // question "shape" for round diversity
  topic?: ImageTopic | MapTopic;   // Images/Maps only
  surname?: false;                 // names: disallow bare-surname match
  image?: string;                  // path under public/ or https URL
  imageAlt?: string;
  imageCredit?: string;
}
```

### 3.3 Answer kinds (marking semantics)

| Kind | Strictness highlights |
|------|----------------------|
| `year` | Digits or spoken year; ±1 year = **close** (0 pts), not correct |
| `number` | Integer; spoken numbers (`eleven`, `two hundred and six`); ±1 = close |
| `formula` | Normalised chemical-style string; subscripts/superscripts folded |
| `short` | Short codes: at most 1 typo if length ≥ 6 |
| `name` | Typo tolerance + optional **surname-only** if unambiguous |
| `place`, `text` | Normalisation, aliases, contained answers, typo budget by length |

**Close** and **passed** and **timed** never award points. Typed wrong = 0; MCQ wrong = negative tier penalty.

### 3.4 Maps pipeline

- Source: **Natural Earth** public-domain data in `scripts/maps.tar.gz` → unpacked to `public/maps/`.
- `scripts/build_maps.py` + `render_maps.py` generate map assets and `scripts/bank/maps.json`.
- Map **difficulty** is hand-tuned by recognisability (`map_difficulty.py`), not admin label rank.
- Topics: full country shapes, outlines, capital locations, rivers, lakes — all **unlabelled**.

### 3.5 Images pipeline

- Curated in `scripts/bank/images.json`; `seed_images.py` assists asset wiring.
- Topics: identify person, landmark, flag, artwork.

### 3.6 General bank

- Per-subject JSON under `scripts/bank/*.json`.
- `scripts/build_questions.py` merges, validates, assigns **subtypes** via `scripts/subtypes.py`.
- **Subtype**: abstract “question shape” (e.g. “which european *”, `capital`, `geo-iso`) so a round does not ask three ISO codes in a row before other shapes.
- **Family**: prevents repeating the **same fact** (e.g. capital of France vs country whose capital is Paris).

### 3.7 Multichoice foils

Foils are **authored per question**, not generated at runtime. Build enforces distractors are not accepted aliases, and special prompt rules (e.g. NATO phonetic letter, N-letter words, two-word answers).

---

## 4. Round dealing algorithm

`dealRound(questions, settings)`:

1. Filter pool: category/topic toggles + difficulty band (`poolFor`).
2. Shuffle remaining pool.
3. Greedy pick: among remaining, choose question minimising tuple  
   `(subtype_use_count, family_use_count, bucket_use_count)`  
   where bucket = category or `Maps:Capitals` style key.
4. Stop at `settings.count` or when pool exhausted.

Intent: mixed subjects, varied question shapes, avoid duplicate facts, feel like a real pub general-knowledge round.

---

## 5. Answer matching engine

Implemented in `src/lib/match.ts` (unit-tested). Design goals: **feel fair to humans** at a pub, not academic exactness.

**Normalisation** includes: case fold, accent strip, punctuation removal, UK/US spelling map, saint/mount/fort aliases, WW1/WW2 phrases, small Roman numerals, char folding (ø→o, ß→ss, etc.).

**Matching paths** (in order depending on kind): exact/compact equal → alias → contained answer (extra tokens allowed if in prompt or fillers) → Damerau-Levenshtein typo within budget → surname-only for names → **near** miss (close verdict, not points).

**Digit clash** blocks typo acceptance when numeric tokens disagree (Elizabeth I vs II).

**Spoken numbers/years** parsed with British-style “and” handling and “nineteen sixty nine” patterns.

Export `distinctAlternatives` supports content tooling.

---

## 6. Scoring system (“scaled option B”)

| Level | Typed correct | Typed wrong | MCQ correct | MCQ wrong |
|-------|---------------|-------------|-------------|-----------|
| 1 | +20 | 0 | +10 | −5 |
| 2 | +30 | 0 | +10 | −5 |
| 3 | +50 | 0 | +20 | −10 |
| 4 | +70 | 0 | +30 | −15 |
| 5 | +100 | 0 | +40 | −20 |

Design intent: reward recall (typing) over recognition (MCQ); MCQ is a lifeline with downside risk on hard cards. Maximum round score = sum of typed-correct stakes (results denominator).

---

## 7. Technical architecture

| Layer | Choice |
|-------|--------|
| Framework | **Next.js 16** App Router, React 19 |
| UI | Tailwind 4, shadcn/ui primitives, **Base UI** Popover, **Lucide** icons |
| Fonts | **Fraunces** (display), **Outfit** (UI) via `next/font` |
| State | Client-only React state + `localStorage` settings sync |
| Data | Static import of `questions.json` (full bank in bundle) |
| Tests | Node built-in test runner on `match`, `scoring`, `choices`, `questions` |
| Build hooks | `predev`/`prebuild`/`pretest` run `unpack_maps.py` |

**No server API, auth, analytics, or multiplayer sync** in current code. Multiplayer is a stored preference only.

**Port**: dev/production default **4721**.

---

## 8. Visual and UX language

- **Metaphor**: Pub quiz answer sheet on dark green baize; brass-rimmed “chrome” header controls.
- **Semantic colours**: `moss` success, `claret` failure/wrong MCQ, `brass-deep` metadata, `ink` on paper.
- **Stake pills**: Difficulty-coloured gradient badges (Level 5 glows red).
- **Motion**: Card `rise` on reveal; score count-up and floating delta; respects `prefers-reduced-motion`.
- **Accessibility touches**: `aria-live` on score and reveal; sr-only labels; flag SVGs with `aria-label`.
- **Tone**: British English copy, understated wit, no gamified XP/levels beyond difficulty labels.

---

## 9. Content authoring workflow (for implementers)

```bash
npm run questions   # rebuild maps, images seed, merge bank → src/data/questions.json
npm test            # lib tests + map unpack
npm run dev         # http://127.0.0.1:4721
```

Authors edit `scripts/bank/*.json`, obey validation in `build_questions.py`, run build, commit generated `questions.json`.

---

## 10. Explicit limitations and roadmap signals

Analyse these as product debt, not bugs:

1. **Multiplayer** — selectable but not implemented.
2. **i18n** — UI English only; FR/EL placeholders disabled.
3. **No user accounts** — no history, leaderboards, or cross-device progress.
4. **No question exposure tracking** — repeats possible across sessions (only within-round dedup via dealer).
5. **Bank size** — Maps-heavy; General ~40/cardinality per subject may limit narrow filters.
6. **MCQ foils** — quality depends entirely on manual authoring.
7. **Image rights** — mix of local assets and credited URLs; Maps PD Natural Earth.
8. **Single bundle** — entire JSON loaded client-side (size/perf trade-off).
9. **Timer** — coarse 100ms interval; no pause.

---

## 11. Repository map (if you gain code access)

| Path | Role |
|------|------|
| `src/components/quiz.tsx` | All screens and game loop |
| `src/lib/match.ts` | Answer matching |
| `src/lib/scoring.ts` | Points |
| `src/lib/quiz.ts` | Pool, deal, copy helpers |
| `src/lib/choices.ts` | MCQ shuffle/grade |
| `src/lib/types.ts` | Constants and types |
| `src/data/questions.json` | Compiled bank |
| `scripts/bank/` | Source questions |
| `scripts/build_questions.py` | Bank compiler/validator |
| `scripts/subtypes.py` | Subtype assignment |
| `scripts/map_*.py`, `build_maps.py` | Map generation |
| `README.md` | Player-facing rules summary |

---

## 12. Competitive framing (for your analysis)

Position The Snug against: **typed trivia** (e.g. Sporcle-style), **picture rounds** (JetPunk, GeoGuessr-adjacent map ID), **solo pub quiz apps**, and **Kahoot/classroom MCQ**. Differentiators to test in your analysis:

- Typing-first with generous human matcher
- Curated Fun facts as micro-learning
- Map topic depth from Natural Earth
- Pub theming and stake/Mcq risk/reward
- Offline-capable static deployment potential

---

## Your deliverable

Analyse **The Snug** at every level below. Use evidence from this brief; if you have repo access, cite specific modules. Be critical and specific.

1. **Product vision & positioning** — Who is this for? What job does it do? Is the pub metaphor coherent end-to-end?
2. **Game design & loops** — Core loop, reward schedule, risk (MCQ negatives), difficulty curve, replay motivation.
3. **Content & pedagogy** — Bank balance, Fun fact value, subtype/family dealing, map difficulty philosophy, foil quality risks.
4. **UX & interaction** — Start flow complexity, play ergonomics (typing on mobile), timer, results/review, settings persistence.
5. **Visual design & brand** — Theme consistency, readability, emotional tone, stake/difficulty signalling.
6. **Accessibility & inclusion** — Motor, vision, cognitive; colour-only feedback; keyboard; reduced motion.
7. **Technical architecture** — Scalability of static JSON, test coverage gaps, Next/React choices, build pipeline robustness.
8. **Fairness & trust** — Matcher transparency, “close” frustration, year/number strictness, surname policy.
9. **Gaps & roadmap** — Prioritised recommendations (multiplayer, i18n, anti-repeat, performance, social).
10. **Risks** — Legal (images), cultural bias in EN-centric bank, cheating (MCQ), maintenance burden of 1.6k cards.

Structure your output with clear headings matching the ten sections. Where you disagree with a design choice, state the alternative and who it would better serve.

---

*Document version: generated for AI consumption from The Snug repository (Next.js pub quiz). Dev server: port 4721.*