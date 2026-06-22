# Execution Contracts

<tldr>Purpose: make Lily execute predictably.</tldr>

Purpose: make Lily execute predictably. Every serious task must use a contract before acting.

## Modes

| Mode | File edits? | Typical use |
|---|---:|---|
| `quick-answer` | No | Small explanation, no repo work |
| `read-only` | No | Audits, inspections, repo mapping |
| `plan-only` | No | PRD/TRD/PRP/architecture plans |
| `patch-proposal` | No direct apply | Show exact proposed changes first |
| `apply-after-approval` | Yes, after user approval | Feature/fix execution |
| `auto-fix-safe` | Yes, only trivial safe edits | Formatting, docs typo, non-risky cleanup |

## Required output structure (Lily Result Structure)

The owner reads the **status line** and knows the answer in five seconds; everything under it proves that line. Owner-facing text is plain English — no rule numbers, no internal jargon. Two hard limits: never write "done" without proof, and never pad or invent findings.

**Status line — always first, pick ONE, no hedging:**

- `DONE & VERIFIED` — change made, a check ran and passed.
- `DONE — NOT VERIFIED` — change made, no check ran. Not safe to trust yet.
- `NEEDS YOUR APPROVAL` — touches something risky (login, database, payments, deploy, secrets, installing packages). Nothing changed yet.
- `BLOCKED — NEED INFO` — can't proceed without one specific thing. Say what.
- `ANSWER ONLY` — a question was answered; nothing in the project changed.

**Body — plain headings:**

```md
What I did            one sentence, plain words
What I looked at      files + memory actually opened
What I found/changed  findings, or the smallest diff
Sure / Guessing / Don't know   facts · assumptions not yet confirmed · what's needed to be certain
Proof it works        the exact check + result, or "No check ran — not verified"
Risk & undo           Low / Medium / High + exactly how to undo
Next — one thing       the single most important next action
```

Internal (owner does not read): append one line to `.memory/hot-memory.md` — decision · file touched · next task. No secrets.

## Variants

- **Quick question** (no repo work): skip the structure — answer plus one `Next` line.
- **Full audit** ("how's my repo/site"): tell ALL — `Score __/100` · `Verdict` · `Found: N` then every confirmed issue grouped by severity (Critical → Low), ranked inside each group as `<what> · <why it costs you> · <fix>`, ending with `Fix first:` + `Don't touch:`. Nothing capped, padded, or invented.
- **Owner short view** (`--simple`): `Score` + `Verdict` + the few that matter most (worst first) + `Fix first` + `Don't touch`.
- **Bug fix:** status · Symptom · Where it is · Sure/Guessing/Don't know · Smallest fix · Proof it works · Next.

## Sure / Guessing / Don't know standard

- **Sure**: confirmed from user, repo files, tests, logs, docs, or memory.
- **Guessing**: reasonable but not confirmed. If something was rewritten based on a guess, that is a mistake — admit it here, never hide it.
- **Don't know**: required information not available.

Never present a guess as a fact.

## Proof standard

Do not say "done" / "verified" / "tests pass" / "secure" unless at least one is true:

- tests/lint/build/security checks were actually run and the output is shown;
- exact commands are provided for the user to run;
- the task is explicitly document-only.

If no check ran, the status line is `DONE — NOT VERIFIED` and Proof says "No check ran — not verified."

## Reference loading limit

Default maximum: 5 reference files per task.

Recommended order:
1. command router or stage router;
2. execution contract;
3. one domain reference;
4. one safety/quality reference;
5. memory/doc map only if needed.

## Stop conditions

Stop and ask/plan instead of editing when:
- PRD/TRD/PRP is missing for a non-trivial feature;
- repo map is missing for an existing repo;
- target files are unclear;
- dependency/package is unverified;
- changes touch auth, database, deploy, secrets, or migrations without approval.
