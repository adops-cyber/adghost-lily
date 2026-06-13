#!/usr/bin/env bash
set -euo pipefail
FAILED=0; staged_files=$(git diff --cached --name-only --diff-filter=ACM || true)
echo 'Pre-Commit Quality Gates v2.1'
if [ -f package.json ] && command -v npm >/dev/null; then
  npm audit --audit-level=high 2>/dev/null || { echo 'FAIL: npm audit high/critical issues'; FAILED=1; }
fi
py_files=$(printf '%s\n' "$staged_files" | grep -E '\.py$' || true)
if [ -n "$py_files" ] && command -v python3 >/dev/null; then python3 -m py_compile $py_files || FAILED=1; fi
if [ -f scripts/check-secrets-patterns.py ]; then python3 scripts/check-secrets-patterns.py . || FAILED=1; fi
if [ -f scripts/verify-changes.py ]; then python3 scripts/verify-changes.py --quick || FAILED=1; fi
# Enforce full security gate on a real app by setting LILY_APP_DIR (e.g. src):
if [ -f scripts/security-gate.py ] && [ -n "${LILY_APP_DIR:-}" ]; then python3 scripts/security-gate.py --dir "$LILY_APP_DIR" --strict || FAILED=1; fi
if printf '%s\n' "$staged_files" | grep -Eq '\.(tsx|jsx|css|scss|astro|vue|svelte)$' && [ -f scripts/design-detect.sh ]; then bash scripts/design-detect.sh . || true; fi
[ "$FAILED" -eq 0 ] || { echo 'Some gates failed. Commit blocked.'; exit 1; }
echo 'All enforced gates passed.'
