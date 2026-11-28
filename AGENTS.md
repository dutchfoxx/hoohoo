<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

## Ultrafast development (default)

Unless the user explicitly says **ship**, **publish**, **PR**, or **merge**, optimize for latency over ceremony.

### Workflow defaults

- **Local preview**: `npm run dev` → http://127.0.0.1:4721 (port **4721**). Do not call publish-app or open a PR for routine edits.
- **Git**: For vibe/ultrafast/fast/local requests, commit directly to **`main`** (or the branch the user names). No feature branch, no PR, unless they ask to ship.
- **Scope**: Touch the smallest surface (usually `src/`). Do not regenerate maps or the question bank unless the user asks for maps/bank/content work.
- **Verification**: Run targeted checks only — e.g. `npm test` for matcher/logic changes, `npm run lint` when you touched many files. Skip browser/computer-use/subagent exploration unless the user asks.
- **Publish**: Never run publish-app unless the user explicitly asks to **publish** or **deploy** the hosted app.

### Repository layout (what to read, what to skip)

| Area | When |
|------|------|
| `src/` | UI, game flow, matching, types — default |
| `scripts/bank/` | Curating new questions (source of truth) |
| `src/data/questions.json` | Built file — change via `npm run questions` after bank edits |
| `public/maps/` | **Ignored in `.cursorignore`** for speed (~50MB SVG). For map work: run `npm run maps` / `npm run questions` or temporarily read paths the user gives; do not grep the whole tree |

### Cloud Agent on this repo

- Dev server should already be up from `.cursor/environment.json` `start` on **4721**.
- Prefer file reads and narrow greps under `src/` over repo-wide search.
- Do not enable heavy MCP/browser passes for small UI tweaks.

### Ship mode (only when the user asks)

1. Use a `cursor/…-1b3d` branch and open a PR if that is what they requested.
2. Merge on Origin when satisfied (`origin pr merge` or the dashboard).
3. **Publish** only when they want the public Cursor app URL updated — merging `main` is not the same as publishing.