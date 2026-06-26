# Owner Mode Scorecard (strict)

<tldr>Load this only for /lily owner audit when the fast path needs the exact strict contract, or when the user asks --deep.</tldr>

Load this only for `/lily owner audit` when the fast path needs the exact strict contract, or when the user asks `--deep`. For most owner audits, the `SKILL.md` fast path is enough.

Purpose: give a non-technical owner a clear verdict without technical depth, unless they ask for it.

## Strict output contract

Every owner audit must output **only** these sections, in this order:

```txt
Score /100
Verdict
Top 5 issues
Risk level
Cost of ignoring
Next best action
Should we fix now? yes/no
```

Rules:

- Never show more than 5 issues unless the user asks for more.
- No deep technical explanation unless the user asks.
- Always end with a single next best action and a yes/no on fixing now.
- Read-only. No files are changed during an audit.

## Scoring guide

```txt
90-100  Healthy. Safe to continue.
70-89   Minor cleanup. Continue with small fixes.
50-69   Needs cleanup before new features.
0-49    Risky. Stop and fix basics first.
```

Risk level is one of: `Low`, `Medium`, `High`, `Critical`.

## Worked example

```txt
Score: 68/100
Verdict: Needs cleanup before new features

Top 5 issues:
1. Backend has no test coverage for login.
2. Secrets are read from code, not environment.
3. No rate limit on the public signup endpoint.
4. README does not match the current setup steps.
5. Some old generated files are still in the repo.

Risk level: Medium

Cost of ignoring:
Future changes can silently break login and signup, and a leaked secret
would be expensive to rotate.

Next best action:
Fix login tests first, then move secrets to environment variables.

Should we fix now? Yes
```

## When to escalate to deep mode

Escalate only if the owner asks `--deep`, or a `Critical` risk (exposed secret, no auth on sensitive endpoint, destructive migration) is found. Then load the matching domain reference (security/auth/database) for the single risky area, not the whole pack.

---

## /lily audit ui — plain-English output template (moved from SKILL.md)

The mandatory plain-English structure for any UI/UX audit (live URL or codebase). Translate jargon; never show rule names or section numbers. Each problem says what it is, why it costs them (leads / trust / clarity / speed), and the fix in one breath.

```txt
## Site
<name> — one plain sentence: what it does + who it's for.

## First impression (the half-second test)
2-3 plain sentences: what a new visitor thinks and whether it looks trustworthy/clear.

## Score: __/100 — <plain verdict: Strong / Solid, a few fixes / Needs work / Rebuild basics>

## What's working (max 5)
- plain bullets

## What's hurting you (max 6, worst first)
- **<plain problem>** — why it costs you, then the fix. (no jargon, no rule refs)

## Couldn't check without running it (needs a live render/speed test)
- look & feel on mobile, load speed, animations, accessibility (color contrast, keyboard)
- Offer once: "Want me to run the visual + speed + accessibility test?" (codebase: start the dev server then Playwright §8; live URL: run against the URL)

## Do this first
1. ... 2. ... 3.  (highest impact first)

## Next
one single next step
```
