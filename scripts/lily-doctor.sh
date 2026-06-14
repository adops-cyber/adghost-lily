#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

# Lily Doctor: checks that Lily is installed correctly and working in this repo.
# Read-only. Never modifies files.

echo "Running Lily Doctor..."
echo

# 1. Syntax-check Lily shell scripts so a broken script is caught early.
syntax_fail=0
for f in scripts/*.sh scripts/memory/*.sh; do
  [ -e "$f" ] || continue
  if ! bash -n "$f" 2>/dev/null; then
    echo "  [XX] shell syntax: $f"
    syntax_fail=1
  fi
done

# 2. Syntax-check the doctor python scripts without writing bytecode
#    (-B avoids creating __pycache__ that the install check would flag).
for f in scripts/check-lily-install.py scripts/check-token-behavior.py scripts/check-golden-tests.py scripts/check-internal-links.py scripts/check-execution-form.py; do
  [ -e "$f" ] || continue
  if ! python3 -B -c "import ast,sys; ast.parse(open(sys.argv[1], encoding='utf-8').read())" "$f" 2>/dev/null; then
    echo "  [XX] python syntax: $f"
    syntax_fail=1
  fi
done

if [ "$syntax_fail" -ne 0 ]; then
  echo
  echo "Lily status: Broken"
  echo "Next action: Fix the script syntax errors listed above."
  exit 1
fi

# 3. Run the install check (prints score + next action).
echo
python3 scripts/check-lily-install.py
