<!-- Imported and integrated from uploaded v2.0 file: QUALITY_GATES.md. Use as scoped reference, not always-loaded context. -->

# 🚦 Quality Gates System v2.0

<tldr>No code moves forward without passing ALL gates.</tldr>

## Gate Philosophy

**No code moves forward without passing ALL gates.**

Each gate is a non-negotiable checkpoint. If a gate fails, the AI MUST fix the issue before proceeding.

## The 7 Quality Gates

### Gate 1: Syntax Gate
**Purpose:** Code compiles without errors.

**Checks:**
```bash
# TypeScript
npx tsc --noEmit

# JavaScript (with JSDoc)
npx tsc --noEmit --allowJs

# Python
python -m py_compile **/*.py

# Rust
cargo check

# Go
go build ./...
```

**Pass Criteria:** Zero compilation errors.
**Fail Action:** Fix all type errors before proceeding.

---

### Gate 2: Lint Gate
**Purpose:** Code follows project style conventions.

**Checks:**
```bash
# ESLint + Prettier (JS/TS)
npx eslint . --max-warnings=0
npx prettier --check .

# Python
ruff check .
black --check .

# Rust
cargo clippy -- -D warnings

# Go
gofmt -d .
golint ./...
```

**Pass Criteria:** Zero lint errors, zero formatting issues.
**Fail Action:** Auto-fix with `eslint --fix` or `prettier --write`, then re-check.

---

### Gate 3: Type Safety Gate
**Purpose:** No `any` types, no implicit conversions.

**Checks:**
```bash
# TypeScript strict mode
npx tsc --noEmit --strict

# Check for 'any' usage
grep -r ": any" src/ || echo "No 'any' types found ✓"

# Check for @ts-ignore
grep -r "@ts-ignore" src/ || echo "No @ts-ignore found ✓"

# Check for @ts-expect-error (allowed only with reason)
grep -r "@ts-expect-error" src/
```

**Pass Criteria:**
- Zero `any` types (unless explicitly justified)
- Zero `@ts-ignore` (use `@ts-expect-error` with explanation)
- All functions have return types
- All props have types

**Fail Action:** Add proper types, remove `any`.

---

### Gate 4: Test Gate
**Purpose:** All tests pass, coverage meets threshold.

**Checks:**
```bash
# Run tests
npm test -- --coverage --coverageThreshold='{"global":{"branches":80,"functions":80,"lines":80,"statements":80}}'

# Or with vitest
npx vitest run --coverage

# Python
pytest --cov=src --cov-report=term-missing --cov-fail-under=80
```

**Pass Criteria:**
- All tests pass
- Coverage >= 80% for new code
- No skipped tests (unless documented why)
- No `.only` in test files

**Fail Action:** Fix failing tests or add missing tests.

---

### Gate 5: Security Gate
**Purpose:** No security vulnerabilities in code or dependencies.

**Checks:**
```bash
# Dependency audit
npm audit --audit-level=moderate

# Secret scan
git-secrets --scan

# Static analysis
npx semgrep --config=auto src/

# Check for hardcoded secrets
grep -r "password\|secret\|token\|key" src/ --include="*.ts" --include="*.js" | grep -v "process.env"
```

**Pass Criteria:**
- Zero critical/high vulnerabilities
- Zero hardcoded secrets
- Zero SQL injection patterns
- Zero XSS vulnerabilities
- All user input is sanitized

**Fail Action:** Fix vulnerabilities, rotate exposed secrets.

---

### Gate 6: Performance Gate
**Purpose:** Code meets performance budgets.

**Checks:**
```bash
# Bundle size check
npm run build
# Check output size < budget

# Lighthouse CI (for web)
npx lhci autorun

# API response time check
# Must be < 200ms for p95

# Database query check
# EXPLAIN ANALYZE for slow queries
```

**Pass Criteria:**
- Bundle size < budget (e.g., 200KB initial)
- API p95 latency < 200ms
- No N+1 queries
- Images optimized

**Fail Action:** Optimize code, add caching, lazy load.

---

### Gate 7: Accessibility Gate (NEW)
**Purpose:** Code is accessible to all users.

**Checks:**
```bash
# axe-core (automated)
npx axe-core src/

# JSX a11y (React)
npx eslint . --ext .tsx --rule 'jsx-a11y/*: error'

# Check for:
# - All images have alt text
# - All interactive elements are keyboard accessible
# - Color contrast ratio >= 4.5:1
# - Form labels are associated
# - ARIA roles are valid
```

**Pass Criteria:**
- Zero axe-core violations
- All images have alt text
- All buttons/links are keyboard accessible
- Color contrast meets WCAG AA

**Fail Action:** Add alt text, fix keyboard navigation, adjust colors.

## Gate Execution Order

```
Code Written
    ↓
Gate 1: Syntax → Fail? → Fix → Re-run
    ↓
Gate 2: Lint → Fail? → Fix → Re-run
    ↓
Gate 3: Type Safety → Fail? → Fix → Re-run
    ↓
Gate 4: Test → Fail? → Fix → Re-run
    ↓
Gate 5: Security → Fail? → Fix → Re-run
    ↓
Gate 6: Performance → Fail? → Fix → Re-run
    ↓
Gate 7: Accessibility → Fail? → Fix → Re-run
    ↓
ALL GATES PASSED → Commit Allowed
```

## Pre-Commit Hook

```bash
#!/bin/bash
# .hooks/pre-commit
set -e

echo "🔍 Running Quality Gates..."

# Gate 1: Syntax
echo "Gate 1: Syntax Check..."
npx tsc --noEmit

# Gate 2: Lint
echo "Gate 2: Lint Check..."
npx eslint . --max-warnings=0
npx prettier --check .

# Gate 3: Type Safety
echo "Gate 3: Type Safety..."
grep -r ": any" src/ && exit 1 || true

# Gate 4: Tests
echo "Gate 4: Tests..."
npm test -- --watchAll=false

# Gate 5: Security
echo "Gate 5: Security..."
npm audit --audit-level=moderate
python3 scripts/check-secrets-patterns.py

# Gate 6: Performance
echo "Gate 6: Performance..."
# Run performance checks

# Gate 7: Accessibility
echo "Gate 7: Accessibility..."
npx eslint . --ext .tsx --rule 'jsx-a11y/*: error'

echo "✅ All gates passed! Commit allowed."
```

## Gate Configuration

```json
{
  "gates": {
    "syntax": { "enabled": true, "blocking": true },
    "lint": { "enabled": true, "blocking": true },
    "typeSafety": { "enabled": true, "blocking": true },
    "test": { "enabled": true, "blocking": true, "coverageThreshold": 80 },
    "security": { "enabled": true, "blocking": true },
    "performance": { "enabled": true, "blocking": false },
    "accessibility": { "enabled": true, "blocking": true }
  }
}
```

## AI Agent Gate Behavior

When AI writes code, it MUST:

```
1. Run Gate 1 immediately after writing
2. Fix syntax errors before anything else
3. Run all gates before claiming "done"
4. If a gate fails, STOP and fix it
5. Never say "tests pass" without running them
6. Never skip gates "to save time"
```
