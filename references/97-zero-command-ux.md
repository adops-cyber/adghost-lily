# Zero-Command UX — Auto-Routing, Sequential Intake & Context Guard (v3.2)

<tldr>Plain English auto-routes to Lily pipelines; complex tasks trigger a hidden [INTAKE] block; finished stages and long sessions trigger a Context Checkpoint banner. SKILL.md only points here — the rules live in this file.</tldr>

This is the heavy logic behind the lean "Zero-Command Auto-Routing & Intake" pointer in `skills/adghost-lily/SKILL.md`. Load it only when you need the exact matrix or rule text. Goal is token *savings*: route correctly, build the right thing once, and tell the user when to start a fresh chat.

## 1. Zero-Command Matrix (plain English → pipeline)

Slash commands still work exactly as before. In addition, **plain natural-language intent auto-routes to the same pipeline** — the user does not need to remember a command. Match on intent, not exact words.

| User says (plain English) | Auto-routed action | Equivalent command |
|---|---|---|
| "make a feature", "build X", "add a system for…" | Sequential Intake → plan-only PRP | `/lily prp` |
| "is this safe?", "check security", "any vulnerabilities?" | Defensive security gate (7 scanners) | `/lily secure` |
| "fix this bug", "it's broken", "throws an error" | Diagnose → smallest fix → Reflection Loop on gate fail | `/lily bug` + Reflection Loop |
| "is it done?", "did tests pass?", "verify this" | Run project checks, Proof required | `/lily verify` |
| "how's my repo/site?", "review everything" | Read-only full audit, tell-all by severity | `/lily audit repo` |
| "make it look good", "the UI is off", "redesign" | UI/UX pipeline (plain-English audit format) | `/lily audit ui` |
| "what's next?", "where were we?" | Memory-first continuation | `/lily next` / `/lily handoff` |
| "just fix the worst thing" | Single highest-priority fix, approval-gated | `/lily fix-one` |
| "improve yourself", "optimize your rules", "what did you learn" | Evolution Loop: audit own performance → propose one approval-gated self-rewrite + token impact | `/lily evolve` |

Rules:
- **Routing is silent.** Do not announce "I am routing you to `/lily prp`." Just run the pipeline and answer in the Output Law form.
- **Ambiguous intent** (could map to two pipelines) → that is an Intake Trigger (§2), not a guess.
- **An explicit slash command always wins** over an inferred route.

## 2. Sequential Intake (when to think, when to skip)

The intake exists to stop the model building the wrong thing — nothing else. It is **off by default**.

**Fast-Path Bypass (default — almost every task).** If the task is a simple bug fix, a direct question, or modifies **< 3 files** → skip intake entirely. **Zero thinking tokens**, no `[INTAKE]` block, no clarifying question. Just do the work via the Agentic Coding Loop.

**Intake Trigger (rare).** Run intake **only** when the task is genuinely **ambiguous**, spans **multiple architectural domains**, or **requires a PRP**. When triggered, reason internally and surface exactly one condensed line — never a verbose bulleted checklist:

```txt
[INTAKE] Goal: <one phrase>. Missing Info: <none | the single gap>. Stage: <stage>. Path: <PRP | gate | fast-path>.
```

**Reference Locking (the payoff).** The intake's job is to pin the **exact Stage** (SKILL.md Stage Router) so you load **exactly one** reference file — one stage → one reference → minimal context window. If the stage is already obvious, intake is unnecessary.

**One-Question Rule (token protection).** If intake finds missing info, do **not** fire 3–4 questions. Ask **exactly one** — the single highest-leverage gap that unblocks the most (e.g. "Before I architect this, which database are we on?"). On that pause, status is `NEEDS YOUR APPROVAL` with the `[INTAKE]` line + the one question; nothing is built or loaded yet.

**Enforcement.** `scripts/check-execution-form.py` returns `FAIL: Missing Sequential Intake` when a reply is a feature/PRP build (auto-detected, or forced with `--require-intake`) but omits the `[INTAKE]` block.

## 3. Universal Context Guard

Long chats silently degrade quality and burn tokens. Two triggers make Lily hand off cleanly to a fresh chat instead of grinding on a bloated context:

- **Stage complete** — when a stage finishes (PRP shipped, audit delivered, feature verified), emit the banner.
- **Context limit** — the journal hook (`scripts/lily-journal.py`) injects `[SYSTEM: CONTEXT LIMIT WARNING]` into `.memory/session-journal.md` once the journal passes 150 lines. When you read that marker, emit the banner.

**Banner (verbatim, IDE-agnostic — no `/clear`, no editor-specific commands):**

```txt
[CONTEXT CHECKPOINT] Task complete. To save your token limits, start a new chat. Context saved to .memory/hot-memory.md.
```

Before emitting it, make sure the task-end memory step actually ran (decision + files + next task appended to `.memory/hot-memory.md`) so the next chat resumes with full state. Never include IDE-specific reset commands — the banner must read the same in Cursor, Claude Code, Codex, and Antigravity.
