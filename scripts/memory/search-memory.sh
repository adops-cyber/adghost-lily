#!/usr/bin/env bash
# search-memory.sh
# Safely search project memory without loading all memory into the AI context.
# Usage: scripts/memory/search-memory.sh "query" [memory-dir]

set -euo pipefail

QUERY="${1:-}"
MEMORY_DIR="${2:-.skill/memory}"
MAX_LINES="${MAX_LINES:-30}"

if [[ -z "$QUERY" ]]; then
  echo 'Usage: scripts/memory/search-memory.sh "query" [memory-dir]'
  echo 'Example: scripts/memory/search-memory.sh "auth refresh bug"'
  exit 1
fi

if [[ ! -d "$MEMORY_DIR" ]]; then
  echo "Memory directory not found: $MEMORY_DIR"
  exit 0
fi

if [[ "$QUERY" =~ [[:cntrl:]] ]]; then
  echo "Invalid query: control characters are not allowed" >&2
  exit 2
fi

printf 'Searching memory for: %s\n\n' "$QUERY"

search_json() {
  local file="$1" label="$2"
  if command -v jq >/dev/null 2>&1; then
    local results
    results=$(jq -r --arg q "$QUERY" '
      paths(scalars) as $p
      | getpath($p) as $v
      | select(($v|tostring|test($q; "i")))
      | "  " + ($p|map(tostring)|join(".")) + ": " + ($v|tostring)
    ' "$file" 2>/dev/null | head -n "$MAX_LINES" || true)
    if [[ -n "$results" ]]; then
      echo "--- $label ($file)"
      echo "$results"
      echo
    fi
  else
    search_text "$file" "$label"
  fi
}

search_text() {
  local file="$1" label="$2"
  local results
  results=$(grep -i -F -C 2 -- "$QUERY" "$file" 2>/dev/null | head -n "$MAX_LINES" || true)
  if [[ -n "$results" ]]; then
    echo "--- $label ($file)"
    echo "$results"
    echo
  fi
}

find "$MEMORY_DIR" -type f \( -name '*.json' -o -name '*.jsonl' -o -name '*.md' -o -name '*.txt' \) 2>/dev/null \
  | sort \
  | while IFS= read -r file; do
      case "$file" in
        *.json) search_json "$file" "JSON memory" ;;
        *) search_text "$file" "Text memory" ;;
      esac
    done

printf 'Search complete. Load only relevant snippets into the AI conversation.\n'
