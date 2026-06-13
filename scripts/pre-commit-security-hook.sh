#!/usr/bin/env bash
# Defensive pre-commit security hook.
# Install: cp scripts/pre-commit-security-hook.sh .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit

set -u

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'
FAILED=0

info() { printf '%b\n' "$1"; }
fail() { printf "%b\n" "${RED}❌ $1${NC}"; FAILED=1; }
warn() { printf "%b\n" "${YELLOW}⚠️  $1${NC}"; }

info '🔒 Running security pre-commit checks...'

if ! git rev-parse --git-dir >/dev/null 2>&1; then
  warn 'Not inside a git repository; skipping pre-commit checks.'
  exit 0
fi

mapfile -t STAGED_FILES < <(git diff --cached --name-only --diff-filter=ACM | sed '/^$/d')
if [ "${#STAGED_FILES[@]}" -eq 0 ]; then
  info "${GREEN}No staged files to scan.${NC}"
  exit 0
fi

# Only scan real files that still exist.
EXISTING_FILES=()
for file in "${STAGED_FILES[@]}"; do
  [ -f "$file" ] && EXISTING_FILES+=("$file")
done

if [ "${#EXISTING_FILES[@]}" -eq 0 ]; then
  info "${GREEN}No existing staged files to scan.${NC}"
  exit 0
fi

info '📋 Checking staged files for obvious secrets...'
for file in "${EXISTING_FILES[@]}"; do
  case "$file" in
    node_modules/*|dist/*|build/*|coverage/*|.next/*|.nuxt/*) continue ;;
  esac

  if grep -Iq . "$file" 2>/dev/null; then
    grep -Eq 'AKIA[0-9A-Z]{16}' "$file" 2>/dev/null && fail "AWS access key pattern detected in $file"
    grep -Eq '-----BEGIN ([A-Z ]+)?PRIVATE KEY-----' "$file" 2>/dev/null && fail "Private key detected in $file"
    grep -Eq 'gh[pousr]_[A-Za-z0-9_]{30,}' "$file" 2>/dev/null && fail "GitHub token pattern detected in $file"
    grep -Eq 'sk-(ant-)?[A-Za-z0-9_-]{32,}' "$file" 2>/dev/null && fail "AI provider API key pattern detected in $file"
    if grep -Eiq '(password|secret|api[_-]?key|token)[[:space:]]*[:=][[:space:]]*[^[:space:]]{12,}' "$file" 2>/dev/null \
      && ! grep -Eiq '(example|sample|dummy|placeholder|test)' "$file" 2>/dev/null; then
      warn "Potential hardcoded credential in $file; manually review."
    fi
  fi

  case "$file" in
    .env|.env.*|*.pem|*.key|*credentials*.json|*service-account*.json)
      fail "Sensitive-looking file staged: $file"
      ;;
  esac

  size=$(wc -c < "$file" 2>/dev/null || echo 0)
  if [ "$size" -gt 10485760 ]; then
    fail "Large file staged (>10MB): $file. Use Git LFS or external storage."
  fi

done

info '🐛 Checking staged JS/TS files for debug statements...'
for file in "${EXISTING_FILES[@]}"; do
  case "$file" in
    *.js|*.jsx|*.ts|*.tsx)
      if grep -nE 'console\.log\(|debugger;' "$file" 2>/dev/null; then
        warn "Debug statement found in $file"
      fi
      ;;
  esac
done

if printf '%s\n' "${EXISTING_FILES[@]}" | grep -qE '(^|/)package(-lock)?\.json$'; then
  info '📦 Checking dependency security...'
  if [ -f scripts/check-dependencies-security.py ]; then
    python3 scripts/check-dependencies-security.py . --fail-on HIGH || FAILED=1
  else
    warn 'scripts/check-dependencies-security.py not found; dependency scan skipped.'
  fi
fi

if [ -f scripts/check-secrets-patterns.py ]; then
  info '🔑 Running full secret scanner...'
  python3 scripts/check-secrets-patterns.py . || FAILED=1
fi

if [ -f scripts/check-security.py ]; then
  info '🔍 Running general security pattern scanner...'
  python3 scripts/check-security.py . || FAILED=1
fi

if [ "$FAILED" -eq 1 ]; then
  printf "%b\n" "${RED}\n❌ Security checks failed. Commit aborted.${NC}"
  printf '%s\n' 'Fix the findings. Bypass only in exceptional cases with: git commit --no-verify'
  exit 1
fi

printf "%b\n" "${GREEN}\n✅ Security pre-commit checks passed.${NC}"
exit 0
