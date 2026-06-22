# AI Builder Workflow

<tldr>This reference tells AI builders how to use the skill without wasting tokens or skipping engineering gates.</tldr>

## Purpose

This reference tells AI builders how to use the skill without wasting tokens or skipping engineering gates.

Supported tools: Claude Code, Cursor, Codex/AGENTS, GitHub Copilot, Antigravity, Cline, Roo, Windsurf, Continue, Gemini, Aider, and normal chat LLMs.

## Minimal Context Policy

1. Read the root instruction file for the tool.
2. Read `.skill/stage-router.md` if present.
3. Read hot memory only if relevant.
4. Load one stage reference.
5. Produce the artifact or patch.
6. Verify.
7. Update memory only with durable facts.

## Stage Order

Idea → PRD → TRD → Flows → Feature Scope → UI/UX → Repo Blueprint → Database → API → Auth/Security → Frontend → Backend → Testing → SEO if website → Launch → Maintenance/Scaling/Audit.

## Builder Rules

- Claude/Cursor/Antigravity should not generate many files until the repo blueprint exists.
- Codex/AGENTS-style agents should keep root instructions compact and route to references.
- Copilot should follow scoped `.github/instructions` and existing repo patterns.
- All builders must separate Sure, Guessing, and Don't know.
- All builders must run the smallest useful verification before claiming completion.

## Output Contract (Lily Result Structure)

```md
Status line (DONE & VERIFIED | DONE — NOT VERIFIED | NEEDS YOUR APPROVAL | BLOCKED — NEED INFO | ANSWER ONLY)
What I did
What I looked at
What I found / changed
Sure / Guessing / Don't know
Proof it works
Risk & undo
Next — one thing
```
