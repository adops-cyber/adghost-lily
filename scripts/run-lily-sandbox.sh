#!/usr/bin/env bash
set -euo pipefail
printf 'AdGhost Lily sandbox checklist\n'
printf '1. Use a branch/worktree for risky work.\n'
printf '2. Run repo tests/lint/build inside isolated branch.\n'
printf '3. Do not run destructive commands without explicit approval.\n'
printf '4. Save memory handoff before merge.\n'
if [ -f package.json ]; then
  echo "Detected package.json. Suggested checks: npm test, npm run lint, npm run build"
fi
if [ -f pyproject.toml ] || [ -f requirements.txt ]; then
  echo "Detected Python project. Suggested checks: python -m py_compile, pytest if configured"
fi
