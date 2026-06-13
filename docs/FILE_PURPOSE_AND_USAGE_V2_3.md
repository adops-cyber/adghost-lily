# File Purpose and Usage — v2.3 Additions

## references/80-lily-command-router.md
Routes `/lily` and `/al` commands to scopes, modes, personas, references, output contracts, and permissions.

## references/81-execution-contracts.md
Defines the required execution format for audits, plans, bugs, PRPs, builds, and handoffs.

## references/82-prp-feature-execution.md
Adds feature-level PRP workflow so Lily executes one feature/fix with full context and validation.

## references/83-existing-repo-map.md
Defines how Lily maps existing repos before edits.

## references/84-lily-personas.md
Defines specialist lenses: UI/UX, backend, security, QA, DevOps, etc.

## references/85-ai-checks-ci.md
Turns Lily rules into repeatable quality checks and CI gate concepts.

## references/86-sandbox-worktree-execution.md
Defines branch/worktree/sandbox workflow for risky changes.

## references/87-command-permission-policy.md
Defines what commands may do and when approval is required.

## references/88-lily-evaluation-harness.md
Defines golden tests for measuring Lily behavior across AI builders.

## scripts/generate-repo-map.sh
Creates a heuristic `REPO_MAP.md` for existing repos.

## scripts/generate-route-map.sh
Creates a route/controller map.

## scripts/generate-dependency-map.sh
Creates a dependency summary for package review.

## scripts/check-command-contracts.py
Validates that command-layer files exist and contain core routing terms.

## scripts/run-golden-tests.sh
Validates golden test definition structure.

## docs/START_HERE.md
Simple human entry point.

## docs/FOR_AI_AGENTS.md
Compact instruction for AI builders to use Lily without token waste.

## docs/FOR_EXISTING_REPOS.md
Existing-repo flow: map, audit, plan, approve, fix, verify, handoff.

## docs/LILY_COMMANDS.md
Public command list.
