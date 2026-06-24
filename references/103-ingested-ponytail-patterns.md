# 103 — Ingested: Ponytail Minimal-Diff Discipline (Lazy Senior Dev)

<tldr>Ponytail's "lazy senior dev" rule, distilled: write only what the task needs, via a decision ladder (needs to exist? → reuse existing → stdlib/native → installed dep → one-liner → only then new code). Lazy about the solution, never about reading or safety — validation, security, error handling, and data-loss handling are never on the chopping block. Enforced for bug fixes by `scripts/check-minimal-diff.py`.</tldr>

## When to load
Any write / build / fix / refactor. The discipline is already a core step in the Agentic Coding Loop (`skills/adghost-lily/SKILL.md`), so this file is the deep reference — load it for the full ladder, the safety carve-outs, or to understand a `check-minimal-diff.py` block. Pairs with `references/92-agent-efficiency.md` (low-token edits) and `references/96-secure-coding-rules.md` (the safety floor minimalism must not undercut).

## The Decision Ladder (walk it before writing any code)
Evaluate top-to-bottom; stop at the first rung that applies. "Lazy about the solution, never about reading" — the ladder runs *after* you understand the problem, not instead of it.

1. **Does this need to exist?** → No: skip it (YAGNI). The cheapest code is the code you don't write.
2. **Already in this codebase?** → Reuse it; don't rewrite. Grep for an existing helper/pattern first.
3. **Stdlib does it?** → Use the standard library.
4. **Native platform feature?** → Use it (built-in API, framework primitive).
5. **Installed dependency?** → Use a dep already in the project.
6. **One line?** → One line.
7. **Only then** → write the minimum that works.

- **DO** match existing names, patterns, and libraries; the diff should read like the surrounding code.
- **DO** keep the change small because it's *necessary*, not golfed — code ends up small as a side effect of need.
- **DON'T** add new abstractions, files, dependencies, services, or config unless the requirement proves they're needed.
- **DON'T** confuse minimal with cryptic: small ≠ code-golf.

## Safety Floor — "Lazy, not negligent"
Minimalism never overrides correctness or safety. These are **never on the chopping block**:

- **Trust-boundary validation** stays intact — validate every input that crosses a boundary.
- **Security** is never cut — authz/ownership, secrets handling, injection/SSRF/upload defenses (`references/96-secure-coding-rules.md`).
- **Data-loss handling** is never cut — transactions, idempotency, safe deletes/migrations.
- **Error handling** remains necessary — don't drop error paths to shrink a diff.
- **Accessibility** is never cut on UI work.

- **DO** fix the root cause, not the symptom — a smaller diff that only masks a symptom is still wrong.
- **DO** check **all callers** before changing a shared function/signature; a "small" local edit can break distant call sites.
- **DON'T** delete validation, auth, or error handling to make a fix look smaller.
- **DON'T** treat the gate as a hard line size cap — if the *correct* fix genuinely needs more code, that's allowed; the gate only blocks *overbuilt bug fixes*, never features/refactors.

## Enforcement (executable, not prose)
- **Write-time:** the **Minimal-Diff Discipline** step in the Agentic Coding Loop (`skills/adghost-lily/SKILL.md`) applies the ladder + safety floor while editing.
- **Gate:** `python scripts/check-minimal-diff.py` (the overbuild blocker). On a **bug fix** (intent read from commit message / branch) that adds more than 50 lines **or** creates a new generic `utils`/`helpers` file, it FAILs (exit 1). **Features and refactors are exempt** — they may legitimately grow.
- **Wired in:** `scripts/verify-changes.py` runs it (verification fails if it fails); `scripts/secure-edit-check.py` runs it in the commit context (blocks the commit on an overbuilt fix).
- **Intensity (Ponytail concept):** upstream ships `lite` / `full` / `ultra` / `off`. Lily's default ≈ `full`; the 50-line / new-helper threshold in `check-minimal-diff.py` is the single dial — raise it for a legacy cleanup, never lower the safety floor.

## Source
github.com/DietrichGebert/ponytail — the "lazy senior dev" minimal-diff ruleset (decision ladder + "lazy, not negligent" safety carve-outs + lite/full/ultra/off intensity). Ingested 2026-06-24; rules + mechanics only, compressed into Lily's format — not the upstream folder structure.
