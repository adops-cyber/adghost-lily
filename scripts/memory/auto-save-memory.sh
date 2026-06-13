#!/bin/bash
set -euo pipefail

if [ ! -d ".skill/memory" ]; then
  exit 0
fi

if command -v node >/dev/null 2>&1 && [ -f "scripts/memory/save-commit-memory.js" ]; then
  node scripts/memory/save-commit-memory.js
fi
