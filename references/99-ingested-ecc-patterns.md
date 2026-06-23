# 99 — Ingested: ECC Patterns (Model Routing · Strategic Compaction · Instincts)

<tldr>Three context-engineering patterns distilled from affaan-m/ECC + everything-claude-code: (1) advisory model routing — hint the user which tier fits the stage; (2) strategic compaction — disable auto-compact, checkpoint state to a file at logical breakpoints; (3) continuous-learning instincts — derive small confidence-weighted behaviors from session history. Lily already journals + hands off; these add the missing routing hint, breakpoint checkpoints, and the instinct loop. Loads on demand; no homunculus folder tree copied.</tldr>

## When to load
A task mentions model choice (Haiku/Sonnet/Opus), context running long / "should I compact", or "what did you learn / improve yourself". Pairs with `references/100-self-improvement-engine.md` (the evolve loop reads these instincts) and `references/97-zero-command-ux.md` (the context-checkpoint banner).

## Concept 1 — Advisory Model Routing
**Source:** ECC `the-shortform-guide.md` → `performance.md # Model selection (Haiku vs Sonnet vs Opus)`.

The harness cannot switch models mid-session, so routing is **advisory**: emit one hint line telling the *user* to switch manually. Never present it as an automatic action.

| Stage / work type | Suggested tier |
|---|---|
| Mechanical: journal parse, link/byte checks, file moves, grep sweeps, sync copies | **Haiku** |
| Default build / fix / audit / code / UI | **Sonnet** |
| Architecture, security gate, ambiguous multi-domain, self-rewrite review (`/lily evolve`) | **Opus** |

- **DO** emit exactly one line when the stage clearly mismatches the likely model: `[MODEL HINT] This stage suits <tier> — consider /model <tier>.`
- **DO** keep it advisory; the user owns the switch.
- **DON'T** emit a hint on every reply, or claim Lily changed the model herself.

## Concept 2 — Strategic Compaction
**Source:** `everything-claude-code/.agents/skills/strategic-compact/SKILL.md` (verbatim thresholds).

Disable auto-compact; compact **manually at logical breakpoints**, after saving state to a file first (PreCompact principle). Lily's `.memory/session-journal.md` + `hot-memory.md` ARE that file — so Lily's version is "checkpoint at a breakpoint", not at a blind line count.

**Suggestion thresholds (advisory, never forced):**
- Context: ~160k on a 200k window · ~250k on a 1M window · re-suggest every +60k growth.
- Tool calls: first nudge ~50 calls · repeat every 25 after.

**Survives compaction:** CLAUDE.md/AGENTS.md instructions · TodoWrite list · memory files · git state · files on disk.
**Lost:** intermediate reasoning · file contents you read · multi-step conversation context · tool-call history/counts · verbally-stated preferences.

- **DO** checkpoint to `hot-memory.md` (decision + files + next) at logical breakpoints — stage done, PRP shipped, audit delivered — then suggest a fresh chat via the `[CONTEXT CHECKPOINT]` banner (`references/97`).
- **DO** treat the journal as the survivable state file: anything not written there is lost on compaction.
- **DON'T** rely on auto-compact to preserve nuance; it drops exactly the reasoning you need.

## Concept 3 — Continuous Learning / Instincts
**Source:** `continuous-learning/SKILL.md` (v1, deprecated 2026-04-28) → `continuous-learning-v2/SKILL.md` (current).

v1 observed via a probabilistic **Stop hook** (~50–80% fire). v2 replaced it with deterministic **Pre/PostToolUse hooks** (100% capture). An **instinct = one trigger, one action**, confidence-weighted, domain-tagged, evidence-backed, scope-aware.

Lily's adaptation (cross-platform, no JSONL pipeline, reuses the existing journal hook):
- **Atomic unit:** one line in `.memory/instincts.md` — `trigger → action (confidence X.X, seen N, domain)`.
- **Confidence 0.3–0.9:** rises when a pattern repeats uncorrected; drops on user correction.
- **Domains:** code-style, testing, git, debugging, workflow, gates.
- **Detection → instinct:** user corrections · error/gate resolutions · repeated workflows.
- **Promotion:** an instinct seen across 2+ sessions with confidence ≥ 0.8 is "stable" — eligible to inform a self-rewrite (`/lily evolve`).

- **DO** derive instincts at **session end** (Stop hook) from `session-journal.md` via `scripts/lily-instincts.py` — lightweight, runs once, doesn't slow the session.
- **DO** keep instincts as guidance; they never auto-edit rules. Promotion only feeds the approval-gated evolve loop.
- **DON'T** run extraction on every prompt (UserPromptSubmit) — it adds latency to every turn; ECC's key design ruling.

## Scripts (Lily's executable backbone)
- Instinct extraction: `python scripts/lily-instincts.py` (wired to session-end hooks).
- Breakpoint checkpoint + prune: `scripts/lily-journal.py` (logical-breakpoint marker + 14-day prune).
- Self-rewrite proposals from instincts: `python scripts/lily-evolve.py` (see `references/100`).

## Source
github.com/affaan-m/ECC (`the-shortform-guide.md`, `the-longform-guide.md`) → github.com/affaan-m/everything-claude-code (`skills/continuous-learning*`, `.agents/skills/strategic-compact/SKILL.md`). Ingested 2026-06-24; concepts + thresholds only, not folder structure.
