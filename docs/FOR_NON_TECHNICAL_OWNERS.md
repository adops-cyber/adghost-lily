# For Non-Technical Owners

This guide is for you if you own a project but do not write code. Lily can check your project, score it, and tell you what to do next, in plain language.

You do not need technical depth unless you ask for it.

## The 6 commands you need

```txt
/lily doctor          Is Lily itself installed and working?
/lily owner audit     Score my project /100 and tell me what to fix.
/lily token audit     Is the AI wasting tokens (money/time)?
/lily judge-response  Was the AI's last answer good or bad?
/lily fix-one         Fix only the single most important thing, safely.
/lily handoff         Summarize what changed and what is next.
```

## What good output looks like

Owner audit always looks like this:

```txt
Score: 68/100
Verdict: Needs cleanup before new features
Top 5 issues: ...
Risk level: Medium
Cost of ignoring: ...
Next best action: Fix login tests first.
Should we fix now? Yes
```

## The No-Overwhelm rule

When you use `/lily owner audit` or add `--simple`, Lily must:

```txt
Never show more than 5 issues unless you ask.
Never explain deeply unless you ask.
Always give one next action.
```

Simple output format:

```txt
## Simple Verdict
## Score
## Top 5 Issues
## What to Fix First
## What Not to Touch
```

## How to know the AI did a bad job

Paste its answer into `/lily judge-response`. If it says `Bad`, ask it to redo in owner mode. A bad answer usually:

```txt
has no score
has no risk level
gives too much theory
gives no next action
changed files without asking
claimed tests passed with no proof
```

## Safe by default

```txt
Audits never change your files.
Fixes show you the files first and ask before editing.
Anything risky (login, database, payments, secrets) needs your approval.
```

## When in doubt

Run these two first:

```txt
/lily doctor
/lily owner audit
```

Then fix one thing at a time with `/lily fix-one`.
