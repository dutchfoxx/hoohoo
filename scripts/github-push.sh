#!/usr/bin/env bash
# Create dutchfoxx/hoohoo on GitHub, push main (+ maps-assets tag), remove old GitHub mirror.
# Requires: GITHUB_TOKEN (repo scope) in env, or run: gh auth login
set -euo pipefail
cd "$(dirname "$0")/.."

NEW_REPO="${GITHUB_NEW_REPO:-dutchfoxx/hoohoo}"
OLD_REPO="${GITHUB_OLD_REPO:-dutchfoxx/the-snug}"

auth_github() {
  if [[ -n "${GITHUB_TOKEN:-}" ]]; then
  echo "$GITHUB_TOKEN" | gh auth login --with-token 2>/dev/null || true
  fi
  gh auth status -h github.com
}

if ! command -v gh >/dev/null 2>&1; then
  echo "Install GitHub CLI (gh) or set GITHUB_TOKEN and use git push manually."
  exit 1
fi

auth_github
gh auth setup-git

if gh repo view "$OLD_REPO" >/dev/null 2>&1; then
  if [[ "${CONFIRM_GITHUB_DELETE:-}" == "1" ]]; then
    echo "Deleting old GitHub repo $OLD_REPO ..."
    gh repo delete "$OLD_REPO" --yes
  else
    echo "Leaving $OLD_REPO in place (set CONFIRM_GITHUB_DELETE=1 to delete it)."
  fi
fi

if gh repo view "$NEW_REPO" >/dev/null 2>&1; then
  echo "Repo $NEW_REPO already exists; pushing."
else
  echo "Creating $NEW_REPO ..."
  gh repo create "$NEW_REPO" --public --description "Who's the hoohoo? — quiz game"
fi

if git remote get-url github >/dev/null 2>&1; then
  git remote set-url github "https://github.com/${NEW_REPO}.git"
else
  git remote add github "https://github.com/${NEW_REPO}.git"
fi

git push -u github main
git push github 'refs/tags/maps-assets' 2>/dev/null || true

echo "Done: https://github.com/${NEW_REPO}"