# 24 — Token Budgeting and Context Discipline

<tldr>Use this when the agent gives long, scattered answers or wastes context by loading too much.</tldr>

Use this when the agent gives long, scattered answers or wastes context by loading too much.

## Core Rule

The root instruction file is not a book. It is a router. Detailed knowledge belongs in scoped references, rules, templates, scripts, and tests.

## Token Budget Targets

| Artifact | Target |
|---|---:|
| `AGENTS.md` | under 8 KB |
| `CLAUDE.md` / `GEMINI.md` | under 4 KB |
| Global tool rules | under 3 KB |
| Scoped rules | under 2 KB each |
| Reference checklists | as long as needed, loaded only on demand |
| User answer | shortest complete answer that preserves correctness |

## Progressive Disclosure Pattern

1. Root rule routes.
2. Scoped rule refines.
3. Reference file provides checklist.
4. Template provides artifact format.
5. Script/test enforces.

## Compact Response Rules

- Prefer tables over essays.
- Use assumptions instead of long caveats.
- Give one next step, not ten options.
- Do not repeat the full checklist if only three items apply.
- When debugging, ask for only the missing log/command output that blocks diagnosis.
- When building, output file plan before patching.

## Prompt

“Answer compactly. Use only the relevant checklist. Do not paste full reference docs. Give current stage, decision, minimum plan, risks, verification, and next prompt.”
