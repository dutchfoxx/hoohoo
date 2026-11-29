#!/usr/bin/env bash
# Push this project to GitHub (requires: gh auth login).
# Usage: ./scripts/github-push.sh [owner/repo-name]
# Example: ./scripts/github-push.sh xavier-bertrandias/the-snug
set -euo pipefail
cd "$(dirname "$0")/.."

if ! command -v gh >/dev/null 2>&1; then
  echo "Install GitHub CLI (gh) and run: gh auth login"
  exit 1
fi

TARGET="${1:-}"
if [[ -z "$TARGET" ]]; then
  echo "Usage: $0 OWNER/REPO   (e.g. xavier-bertrandias/the-snug)"
  exit 1
fi

if git remote get-url github >/dev/null 2>&1; then
  git remote set-url github "https://github.com/${TARGET}.git"
else
  git remote add github "https://github.com/${TARGET}.git"
fi

if gh repo view "$TARGET" >/dev/null 2>&1; then
  git push -u github main
  git push github 'refs/tags/maps-assets' 2>/dev/null || true
else
  gh repo create "$TARGET" --public --source=. --remote=github --push
  git push github 'refs/tags/maps-assets' 2>/dev/null || true
fi

echo "Done: https://github.com/${TARGET}"