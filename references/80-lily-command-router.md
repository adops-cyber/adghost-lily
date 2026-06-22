# AdGhost Lily Command Router

<tldr>Purpose: resolve short commands such as /lily audit ui or /al bug login 500 into predictable low-token workflows.</tldr>

Purpose: resolve short commands such as `/lily audit ui` or `/al bug login 500` into predictable low-token workflows.

This file is **deep routing help**. For common commands, `SKILL.md` fast paths are enough and this file should not be loaded.

## Command grammar

```txt
/lily <verb> [scope] [target] [flags]
/al <verb> [scope] [target] [flags]
```

Aliases:
- `/al` = `/lily`
- `ui` = visual UI/UX audit, not frontend code audit
- `repo` = repository health and structure
- `prp` = feature-level executable plan

## Memory-first rule

For existing repos, resolve context in this order before loading references:

```txt
.memory/ → .skill/memory/ → latest handoff/session → README/architecture summary → reference only if needed
```

This avoids reloading long reference docs when project memory already contains stack, conventions, architecture, current stage, risky files, or prior bugs.

## Resolution contract

Every command resolves to:

```yaml
command:
  verb: audit | plan | prd | trd | flow | repo | prp | execute-prp | redesign | bug | test | memory | package | handoff | final-audit | doctor | judge-response | fix-one
  scope: repo | backend | frontend | ui | ux | design-system | security | api | database | tests | seo | performance | accessibility | full | owner | token | install
  mode: read-only | diagnose-first | plan-only | patch-proposal | apply-after-approval | auto-fix-safe
  persona: product | architect | backend | frontend | ux | security | qa | devops | seo | investigator | writer
  fast_path_allowed: true | false
  reference_policy: none | one-if-needed | deep
  max_reference_files: 0 for fast path, 1 for scoped deep task, 2 for cross-domain task
  must_output_contract: true
```

## Tight command table

| Command | Mode | Fast path | Reference policy |
|---|---|---:|---|
| `/lily doctor` | read-only | yes | none (runs scripts) |
| `/lily owner audit` | read-only | yes | none unless `--deep` |
| `/lily token audit` | read-only | yes | none unless `--deep` |
| `/lily judge-response` | read-only | yes | none |
| `/lily fix-one` | patch-proposal after approval | yes | none unless risky change |
| `/lily audit repo --simple` | read-only | yes | none unless `--deep` |
| `/lily audit repo` / `full` | read-only (auto-chains all scans) | yes | one-if-needed for large/unclear repos |
| `/lily audit ui` | read-only | yes | one-if-needed for tokens/design-system/motion |
| `/lily audit frontend` | read-only | yes | one-if-needed for complex framework issues |
| `/lily audit backend` | read-only | yes | one-if-needed for architecture/API/DB deep dive |
| `/lily audit security` | read-only | yes | one-if-needed for high-risk auth/upload/deploy |
| `/lily audit docs` | read-only | yes | none unless `--deep` |
| `/lily bug <issue>` | diagnose-first | yes | one-if-needed if memory/evidence is insufficient |
| `/lily prp <feature>` | plan-only | yes | one-if-needed for formal PRP |
| `/lily handoff` | summary-only | yes | none unless memory system is missing |
| `/lily next` | planning-light | yes | none |
| `/lily start` | planning-light | partial | one-if-needed |
| `/lily prd` | plan-only | partial | formal PRD reference if requested |
| `/lily trd` | plan-only | partial | formal TRD reference if requested |
| `/lily execute-prp` | apply-after-approval | no | PRP + permission policy required |
| `/lily final-audit` | read-only | partial | quality/final audit reference if needed |

## Default safety

- Audit commands are read-only.
- `/lily audit repo` and `/lily audit full` are comprehensive: one pass over security + structure + frontend + backend + UI + docs/code, merged into a single consolidated report. Do not equate `repo` with structure-only.
- Read-only steps auto-chain. Never ask permission between scans or file reads; finish the audit, then give one ranked next-action list. Approval is required only before a write/fix.
- Bug commands are diagnose-first, then patch-proposal.
- Build/fix commands require PRD/TRD/repo map or a PRP for non-trivial work.
- Auth, database, migration, dependency, deployment, delete, or large refactor changes require explicit approval.
- Unknowns must be marked; do not guess.

## Flag examples

```txt
/lily audit repo --simple --no-fix
/lily audit ui --simple --no-fix
/lily audit backend --deep --mode read-only
/lily bug login 500 --diagnose-first
/lily prp image-upload --scope security
/lily execute-prp image-upload --approved
```

## Token discipline

1. Try `SKILL.md` fast path first.
2. Check memory before references.
3. Load this router only if command routing is unclear or `--deep` is requested.
4. Load max one domain reference for scoped tasks.
5. Produce the command output contract.
6. Stop after one next action.
