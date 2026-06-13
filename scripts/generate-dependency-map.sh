#!/usr/bin/env bash
set -euo pipefail
ROOT="${1:-.}"
OUT="${2:-DEPENDENCY_MAP.md}"
cd "$ROOT"
: > "$OUT"
printf '# Dependency Map\n\n' >> "$OUT"
if [ -f package.json ]; then
  printf '## npm package.json\n\n```json\n' >> "$OUT"
  node -e "const p=require('./package.json'); console.log(JSON.stringify({dependencies:p.dependencies||{},devDependencies:p.devDependencies||{}},null,2))" >> "$OUT" || true
  printf '\n```\n' >> "$OUT"
fi
if [ -f pyproject.toml ]; then printf '\n## Python pyproject.toml\n\n- Found pyproject.toml\n' >> "$OUT"; fi
if [ -f requirements.txt ]; then printf '\n## Python requirements.txt\n\n```txt\n' >> "$OUT"; sed -n '1,200p' requirements.txt >> "$OUT"; printf '\n```\n' >> "$OUT"; fi
if [ -f go.mod ]; then printf '\n## Go modules\n\n```txt\n' >> "$OUT"; sed -n '1,120p' go.mod >> "$OUT"; printf '\n```\n' >> "$OUT"; fi
printf '\n## Review Notes\n\nVerify suspicious or unknown packages before installing/upgrading.\n' >> "$OUT"
echo "Dependency map written to $OUT"
