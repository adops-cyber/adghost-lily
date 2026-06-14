#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

required=(
  "AGENTS.md"
  "CLAUDE.md"
  "GEMINI.md"
  "skills/adghost-lily/SKILL.md"
  "references/23-agent-tool-flaws.md"
  "references/24-token-budgeting.md"
  "references/25-agent-permissions-sandbox.md"
  "references/26-clean-build-protocol.md"
  "references/27-hallucination-control.md"
  "references/28-agent-debugging-protocol.md"
  "references/29-agent-adapters.md"
  "templates/REPO_BLUEPRINT.md"
  "references/31-stack-specific-repo-patterns.md"
  "references/30-repo-structure-blueprints.md"
)

for f in "${required[@]}"; do
  test -f "$f" || { echo "Missing $f"; exit 1; }
done

python3 scripts/check-token-budget.py
python3 scripts/check-secrets-patterns.py


# v1.5 planning architecture files
for f in references/52-prd-template.md references/53-trd-template.md references/54-user-flow-guide.md references/55-backend-architecture.md references/56-database-schema-guide.md references/57-api-design-guide.md references/58-cqrs-event-sourcing.md references/59-monitoring-observability.md; do
  [ -f "$f" ] || { echo "Missing $f"; exit 1; }
done

echo "AdGhost Lily planning-architecture structure OK"

# v1.4 security gate files
for f in references/32-security-gate-model.md references/38-security-hardening-guide.md templates/SECURITY_CHECKLIST.md scripts/check-secrets-patterns.py scripts/check-dependencies-security.py scripts/check-security.py; do
  test -f "$f" || { echo "Missing $f"; exit 1; }
done


# v1.7 AI-builder memory-flow files
for f in \
  references/63-ai-builder-workflow.md \
  references/64-stage-prompt-system.md \
  references/65-memory-operations.md \
  references/66-bug-finding-debugging-memory.md \
  references/67-doc-reference-map.md \
  prompts/stage-prompts.md \
  templates/memory/session-memory-template.json \
  scripts/memory/search-memory.sh \
  scripts/memory/snapshot-memory.sh \
  scripts/setup-project.sh; do
  test -f "$f" || { echo "Missing $f"; exit 1; }
done

python3 scripts/check-memory-system.py
python3 -m py_compile scripts/check-memory-system.py
bash -n scripts/memory/search-memory.sh
bash -n scripts/memory/snapshot-memory.sh
bash -n scripts/setup-project.sh
node --check scripts/memory/compress-memory.js >/dev/null

echo "AdGhost Lily branded AI-builder structure OK"

# v2.3 execution router files
for f in \
  references/80-lily-command-router.md \
  references/81-execution-contracts.md \
  references/82-prp-feature-execution.md \
  references/83-existing-repo-map.md \
  references/84-lily-personas.md \
  references/85-ai-checks-ci.md \
  references/86-sandbox-worktree-execution.md \
  references/87-command-permission-policy.md \
  references/88-lily-evaluation-harness.md \
  templates/INITIAL.md \
  templates/PRP.md \
  templates/REPO_MAP.md \
  templates/COMMAND_OUTPUT.md \
  prompts/lily-command-prompts.md \
  scripts/generate-repo-map.sh \
  scripts/generate-route-map.sh \
  scripts/generate-dependency-map.sh \
  scripts/check-command-contracts.py \
  scripts/check-golden-tests.py \
  scripts/check-internal-links.py \
  scripts/run-golden-tests.sh; do
  test -f "$f" || { echo "Missing $f"; exit 1; }
done

python3 scripts/check-command-contracts.py
python3 scripts/check-internal-links.py
bash -n scripts/generate-repo-map.sh
bash -n scripts/generate-route-map.sh
bash -n scripts/generate-dependency-map.sh
bash -n scripts/create-lily-worktree.sh
bash -n scripts/run-lily-sandbox.sh
bash scripts/run-golden-tests.sh

echo "AdGhost Lily v2.3.2 zero-reference fast-path structure OK"

# v2.3.3 owner & doctor files
for f in \
  scripts/lily-doctor.sh \
  scripts/check-lily-install.py \
  scripts/check-token-behavior.py \
  docs/LILY_DOCTOR.md \
  docs/FOR_NON_TECHNICAL_OWNERS.md \
  references/89-owner-mode-scorecard.md \
  references/90-token-behavior-audit.md \
  references/91-fix-one-thing-workflow.md \
  templates/RESPONSE_QUALITY_SCORECARD.md \
  templates/FIX_ONE_PLAN.md \
  prompts/judge-response-prompts.md; do
  test -f "$f" || { echo "Missing $f"; exit 1; }
done

bash -n scripts/lily-doctor.sh
python3 -B -c "import ast; ast.parse(open('scripts/check-lily-install.py', encoding='utf-8').read())"
python3 -B -c "import ast; ast.parse(open('scripts/check-token-behavior.py', encoding='utf-8').read())"
python3 scripts/check-token-behavior.py >/dev/null
python3 scripts/check-lily-install.py >/dev/null || true

# Confirm all four SKILL.md copies are identical.
python3 - <<'PY'
import hashlib, sys
copies = [
    'skills/adghost-lily/SKILL.md',
    '.claude/skills/adghost-lily/SKILL.md',
    '.cursor/skills/adghost-lily/SKILL.md',
    '.codex/skills/adghost-lily/SKILL.md',
]
digests = {hashlib.sha256(open(c, 'rb').read()).hexdigest() for c in copies}
if len(digests) != 1:
    print('SKILL.md copies are not identical')
    sys.exit(1)
print('SKILL.md copies identical')
PY

echo "AdGhost Lily v2.3.3 owner & doctor structure OK"

# v2.4.0 enforced quality files
for f in \
  scripts/verify-changes.py \
  scripts/check-spec-gate.py \
  references/92-agent-efficiency.md \
  references/93-spec-task-gate.md \
  references/94-enforced-verification.md \
  templates/TASKS.md \
  .cursor/rules/35-agent-efficiency.mdc \
  .claude/rules/35-agent-efficiency.md; do
  test -f "$f" || { echo "Missing $f"; exit 1; }
done

python3 -B -c "import ast; ast.parse(open('scripts/verify-changes.py', encoding='utf-8').read())"
python3 -B -c "import ast; ast.parse(open('scripts/check-spec-gate.py', encoding='utf-8').read())"
python3 scripts/verify-changes.py >/dev/null
python3 scripts/check-spec-gate.py >/dev/null

echo "AdGhost Lily v2.4.0 enforced quality structure OK"

# v2.4.1 security enforcement files
for f in \
  scripts/security-gate.py \
  references/95-security-enforcement.md; do
  test -f "$f" || { echo "Missing $f"; exit 1; }
done

python3 -B -c "import ast; ast.parse(open('scripts/security-gate.py', encoding='utf-8').read())"
python3 scripts/security-gate.py >/dev/null

echo "AdGhost Lily v2.4.1 security enforcement structure OK"

# Clean generated bytecode so the doctor does not flag junk.
find . -type d -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true
