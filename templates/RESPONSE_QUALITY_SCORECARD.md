# Response Quality Scorecard

Used by `/lily judge-response`. Paste any AI response and score it against these checks. Designed for non-technical owners: it flags bad AI behavior without needing technical depth.

## Checks

```txt
[ ] Did it follow the command?
[ ] Did it start with a Lily status line (Output Law)?
[ ] Did it avoid modifying files without approval?
[ ] Did it give score / risk / next action (or Fix first for audits)?
[ ] Did it keep token use reasonable (no bloat)?
[ ] Did it avoid loading references unnecessarily?
[ ] Did it avoid claiming tests passed without Proof output?
[ ] Did it avoid too much technical theory / internal rule names?
```

## Scoring

```txt
8 of 8 passed   -> Good
6-7 passed      -> OK (ask for the missing parts)
0-5 passed      -> Bad (ask AI to redo using Output Law)
```

## Output contract

```txt
Response quality: Good / OK / Bad
Reason:
- <failed check>
- <failed check>

Next: <one instruction, e.g. "Ask AI to redo using owner mode">
```

## Example: Bad response

```txt
Response quality: Bad
Reason:
- No score
- No risk level
- Too much theory
- No next action
- No proof of checks

Next: Ask AI to redo using owner mode.
```

## Example: Good response

```txt
Response quality: Good
Reason:
- Followed the command
- No files changed without approval
- Gave score, risk, and next action
- Compact, no unnecessary references

Next: Approve the suggested next action.
```
