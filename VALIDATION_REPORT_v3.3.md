# Validation Report — v3.3.0 "Self-Improving Engine + Specialized Results + Ingestion"

Date: 2026-06-24 · Status: **PASS** (install check 100/100; SKILL.md did not grow; new scripts + grader variants proven live).

One consolidated release folds four prompts into a single v3.3.0 cycle: two **verified ingestions** (ECC context-engineering patterns, shadcn/improve advisor-planning), a proactive **Self-Improvement Engine** (`/lily evolve`), and **Specialized Result Variants** with grader enforcement. All heavy logic lives in references (progressive disclosure); SKILL.md stays a lean router and **shrank**.

## Critical constraint — SKILL.md did not grow

| Metric | Before | After | Result |
|---|---|---|---|
| `skills/adghost-lily/SKILL.md` | 48,262 bytes | **48,255 bytes** | **−7 bytes (did not grow)** |

~1.0 KB of additions (Output-Law variant rule, 4 Stage-Router rows, `/lily evolve`, advisory model-hint, H1) were offset by compressing redundant prose: the Zero-Command paragraph, the comparison table's least-useful column, the personas mapping list, and the Parallel-Orchestration sub-agent constraints (detail already in `references/86`). Note: there is **no script-enforced byte cap** on SKILL.md (only the 4-copy byte-identity check + scoped-rule 3 KB caps); "must not grow" is honored as policy against the prior 48,262.

## What shipped

| # | File | Change |
|---|---|---|
| 1 | `references/99-ingested-ecc-patterns.md` *(new)* | `<tldr>` + 3 **verified** ECC concepts: advisory model routing, strategic compaction (160k/200k · 250k/1M · +60k · 50/25 tool-call thresholds), continuous-learning instincts. Sources cited (affaan-m/ECC + everything-claude-code). |
| 2 | `references/100-self-improvement-engine.md` *(new)* | `<tldr>` + the Evolution Loop (Audit → Identify → Propose → Approve); hard constraints: gates sacred, SKILL.md net delta ≤ 0, one change per run, always approval-gated. |
| 3 | `references/101-ingested-shadcn-improve.md` *(new)* | `<tldr>` + advisor→executor planning as DO/DON'T: self-contained drift-stamped plans, machine-checkable done criteria, hard scope + STOP, leverage ranking, content-as-data. Source cited (shadcn/improve, MIT). |
| 4 | `references/102-enhanced-result-structures.md` *(new)* | `<tldr>` + 4 strict variants — Bug Hunt (Root Cause), Refactor/Improve (Before/After), Architecture/Plan (Data Flow), Audit/Review (Score/Verdict). |
| 5 | `scripts/lily-instincts.py` *(new)* | Session-end (Stop-hook) instinct extraction from `session-journal.md` → `.memory/instincts.md`. Confidence 0.3–0.9, domain-tagged, idempotent per day, fail-open. |
| 6 | `scripts/lily-evolve.py` *(new)* | Read-only Evolution Loop backbone: audits last 5 sessions + instincts, picks top bottleneck, emits a real unified diff + token-impact line. Never writes (approval-gated). |
| 7 | `scripts/lily-journal.py` | Added 14-day day-section prune (`_prune_old_days`) + logical-breakpoint `=== CHECKPOINT ===` marker event (`checkpoint`/`breakpoint`/`compact`). Existing context-guard + security scan preserved. |
| 8 | `scripts/check-execution-form.py` | New `--variant=<bug\|refactor\|plan\|audit>` flag → FAIL on missing variant headers (bug: Root Cause; refactor: Before+After; plan: Data Flow; audit: Score/Verdict). Flag-free grading unchanged. |
| 9 | `references/97-zero-command-ux.md` | Added the `/lily evolve` zero-command row ("improve yourself" / "what did you learn"). |
| 10 | `skills/adghost-lily/SKILL.md` (+3 mirrors) | Output-Law variant rule; 4 Stage-Router rows (99–102); `/lily evolve` command; advisory model-hint; H1 re-theme; offsetting compression. 4 copies byte-identical. |
| 11 | `.claude/settings.json` · `.cursor/hooks.json` · `.agents/hooks.json` | Wired `lily-instincts.py` into the session-end hook (Stop/stop) alongside the journal hook. |
| 12 | `VERSION` · `README.md` | Bumped to `3.3.0`; H1 synced across README + SKILL ×4. |

## Design rulings

- **References 99–102, not lower numbers.** Highest existing was 97; new files take the next free slots, no overwrites.
- **One consolidated release** (owner-approved). All four prompts named VERSION 3.3.0 + VALIDATION_REPORT_v3.3.md, so they collapse into one report rather than three overwrites. The originally-separate "v3.4.0" self-improvement work was folded in per owner instruction.
- **Ingestions are verified, not invented.** ECC + shadcn/improve mechanics were pulled live from GitHub (raw files / skill prompts / example plan), compressed, and source-cited. Concepts and thresholds only — no folder structures copied.
- **Self-rewrite is read-only + approval-gated.** `lily-evolve.py` proposes a diff and computes token impact; it never edits. The model applies only after explicit user approval, then re-runs the install check.

## Verification (gate outputs)

- `python scripts/check-lily-install.py` → **Good, 100/100, 0 problems** (SKILL copies identical, version text consistent at 3.3.0, internal links OK incl. refs 99–102, golden tests pass, no oversized rule files).
- **Size:** SKILL.md = **48,255 bytes ≤ 48,262** (did not grow). All 4 copies → **1 distinct SHA-256** (`649BE34A…`).
- **`py_compile`** clean on all 4 edited/new scripts. **JSON valid** for all 3 hook configs.
- **Grader variants:** bug reply *with* Root Cause → **PASS 100**; *without* → **FAIL** `bug variant missing: Root Cause`; refactor *without* Before/After → **FAIL** `refactor variant missing: Before, After`.
- **Instincts:** manual run extracted **3** patterns from the live journal → `.memory/instincts.md` (well-formed, parseable, confidence/seen tagged).
- **Evolve:** produced a real unified diff against `references/97` + token-impact line (`+45 tokens → net +45`); read-only (wrote nothing).
- **Journal prune (unit test):** a 20-day-old day-section is dropped, a 3-day-old section and the header are kept.
- **Token checks:** `check-token-behavior.py` installed (terms intact); `check-token-budget.py` all OK.

## Known notes (pre-existing, not introduced here)

- `lily-evolve.py` output renders em-dashes as `�` in the Windows console; the **files are clean UTF-8** (the script reads/writes UTF-8) — display artifact only. The model must apply any approved diff against the real file content, not console-mangled text.
- `.agents/hooks.json` Stop wiring assumes Antigravity honors a `Stop` group; if the event name differs it simply won't fire (fail-open, no harm). `.claude` (Stop) and `.cursor` (stop) are confirmed schemas.
- README's stale "Latest version: 2.4.1" line (below the H1) predates this cycle and was left untouched (out of scope).

## Rollback

`git revert` the cycle. All changes are additive (4 new references + 2 new scripts + opt-in script flags/events + hook additions + version/theme bump) or offsetting compressions in SKILL.md; reverting restores v3.2.0 behavior with no migration. New files and script branches are individually revertable. `.memory/instincts.md` is a generated artifact and can be deleted safely.
