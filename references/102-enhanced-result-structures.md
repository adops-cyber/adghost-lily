# 102 — Enhanced Result Structures (Specialized Variants)

<tldr>The lean generic Output Law body (Summary & Changes / Proof if a check ran / Next, plus Risk & Rollback only for dangerous-surface changes) is the floor. For bugs, refactors, plans, and audits, Lily must use the SPECIALIZED variant whose headers force the useful information for that task type. Status line is always one of the 5 canonical labels; only the body headers specialize. Grade with `python scripts/check-execution-form.py --variant=<bug|refactor|plan|audit> <file>`.</tldr>

## Rule
The first line is always exactly one canonical status label (`DONE & VERIFIED` | `DONE — NOT VERIFIED` | `NEEDS YOUR APPROVAL` | `BLOCKED — NEED INFO` | `ANSWER ONLY`). Then pick the body variant that matches the task. If none matches, use the generic Output Law body. Never mix variants. Owner-facing text stays plain English — no rule numbers.

## Variant: Refactor / Improve  (inspired by shadcn/improve)
Use for "clean this up", "refactor", "improve", "reduce tech debt".

| Header | Content |
|---|---|
| **Target** | The file/module/function changed (e.g. `auth.ts`). |
| **Before (Smell)** | The concrete problem (e.g. `Nested callbacks, 300 lines, dup config`). |
| **After (Improvement)** | The new shape (e.g. `Async/await, split into 3 files`). |
| **Impact (Perf/Readability)** | Measurable or structural gain. |
| **Proof (Tests/Lint)** | Real command output (`All 12 tests passed`, lint clean). |
| **Next** | One thing. |

## Variant: Bug Hunt
Use for "fix this bug", "it's broken", "throws an error", "crash".

| Header | Content |
|---|---|
| **Symptom** | What the user observes. |
| **Root Cause (not symptom)** | The actual cause, one line — never restate the symptom. |
| **Affected Layers** | Which layers/files the cause touches. |
| **Smallest Fix** | The minimal safe change. |
| **Proof** | Repro now passing / test output. |
| **Next** | One thing. |

## Variant: Architecture / Plan
Use for "design", "architecture", "plan a feature", PRP planning.

| Header | Content |
|---|---|
| **Goal** | One phrase. |
| **Data Flow** | How data moves (inputs → processing → outputs/stores). |
| **DB/API Impact** | Schema, endpoints, migrations touched. |
| **Components to Build** | Discrete buildable units. |
| **Risks** | What could go wrong + mitigation. |
| **Next** | One thing. |

## Variant: Audit / Review
Use for `/lily audit`, `/lily owner audit`, review tasks. (Matches the existing owner short-view headers — Score/Verdict/Fix first/Don't touch — so the grader's audit detection stays green.)

| Header | Content |
|---|---|
| **Score** | `__/100`. |
| **Verdict** | Plain verdict (Strong / Solid, a few fixes / Needs work / Rebuild basics). |
| **Critical Blockers** | Must-fix-before-ship, worst first. |
| **Fix First** | The single highest-leverage fix. |
| **Don't Touch** | What's working — leave it. |
| **Next** | One thing. |

## DO / DON'T
- **DO** match the variant to the task type automatically (a bug fix → Bug Hunt headers, no exceptions).
- **DO** keep Root Cause distinct from Symptom; keep Before distinct from After.
- **DO** put real command output under Proof — never a claim.
- **DON'T** use the generic body when a specialized variant fits.
- **DON'T** drop the status line or add a second one.
- **DON'T** invent metrics under Impact/Proof — if not measured, say so.

## Enforcement
`scripts/check-execution-form.py --variant=<type>`:
- `--variant=bug` → FAIL if `Root Cause` header is missing.
- `--variant=refactor` → FAIL if `Before` AND `After` are missing.
- `--variant=plan` → FAIL if `Data Flow` is missing.
- `--variant=audit` → FAIL if `Score` / `Verdict` are missing (shares the existing audit checks).
Without `--variant`, grading falls back to the generic Output Law (unchanged; golden tests stay green).
