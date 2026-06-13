#!/usr/bin/env bash
set -euo pipefail
NAME="${1:-}"
if [ -z "$NAME" ]; then
  echo "Usage: scripts/create-lily-worktree.sh <task-name>" >&2
  exit 2
fi
SAFE_NAME="$(printf '%s' "$NAME" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9._-]+/-/g; s/^-+|-+$//g')"
[ -n "$SAFE_NAME" ] || { echo "Invalid task name" >&2; exit 2; }
BRANCH="lily/$SAFE_NAME"
TARGET="../$(basename "$(pwd)")-$SAFE_NAME"
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || { echo "Not inside a git repo" >&2; exit 1; }
git worktree add -b "$BRANCH" "$TARGET"
echo "Created worktree: $TARGET"
echo "Branch: $BRANCH"
