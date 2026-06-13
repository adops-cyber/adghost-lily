#!/usr/bin/env bash
set -euo pipefail
ROOT="${1:-.}"
OUT="${2:-ROUTE_MAP.md}"
cd "$ROOT"
: > "$OUT"
printf '# Route Map\n\n' >> "$OUT"
printf '## Candidate Routes / Controllers\n\n' >> "$OUT"
find . -maxdepth 8 -type f \( -path '*/routes/*' -o -path '*/api/*' -o -name 'route.*' -o -iname '*controller*' -o -iname '*handler*' \) \
  | sed 's#^./##' | grep -v '^node_modules' | sort | sed 's#^#- #' >> "$OUT" || true
printf '\n## Notes\n\nReview manually. This is a heuristic map, not proof of complete API coverage.\n' >> "$OUT"
echo "Route map written to $OUT"
