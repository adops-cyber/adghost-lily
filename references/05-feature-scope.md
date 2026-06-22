# 05 — Feature Scope and MVP Boundary

<tldr>Prevent feature creep.</tldr>

## Goal

Prevent feature creep.

## Buckets

| Bucket | Meaning |
|---|---|
| Must-have | Required for V1 to work |
| Should-have | Useful but not essential |
| Later | Good after validation |
| Delete | Waste, ego, or confusion |

## Scope Rules

- One primary user problem per V1.
- One primary conversion/action per page/screen.
- Do not build admin complexity before operational need.
- Do not build dashboards without clear decisions users can make from the data.
- Do not build automation before manual workflow is understood.

## Prompt

```md
Review these features and create a strict V1 scope.
Features: [list]
Classify as must-have, should-have, later, or delete.
Explain what to build first, what to delay, and what will create unnecessary complexity.
```
