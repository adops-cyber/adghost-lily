#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
missing=0
for f in tests/golden/*.md; do
  [ -e "$f" ] || continue
  grep -q '^# Input Prompt' "$f" || { echo "Missing Input Prompt: $f"; missing=1; }
  grep -q '^## Expected Behavior' "$f" || { echo "Missing Expected Behavior: $f"; missing=1; }
  grep -q '^## Forbidden Behavior' "$f" || { echo "Missing Forbidden Behavior: $f"; missing=1; }
done
[ "$missing" -eq 0 ] || exit 1
echo "Golden test definitions OK"
echo "Manual/agent execution still required to score outputs."
