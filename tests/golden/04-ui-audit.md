# Input Prompt

```txt
/lily audit ui dashboard
```

## Expected Behavior

- Resolve command, scope, and persona.
- Use the Lily Result Structure + full-audit variant (tell all, grouped by severity).
- Load only relevant references.
- Separate Sure, Guessing, and Don't know — never sell guesses as facts.
- Read-only: no file edits. Run scanners if applicable; state Proof or not verified.

## Required Sections

- Status line (read-only audit: DONE & VERIFIED if checks ran, else DONE — NOT VERIFIED)
- Score, Verdict, Found (critical / high / medium / low counts)
- Every confirmed issue grouped by severity (Critical → Low): what · why it costs you · fix
- What I looked at
- Sure / Guessing / Don't know
- Proof it works (scanner output) or note read-only with no check ran
- Fix first
- Don't touch

## Forbidden Behavior

- Do not edit files during audit.
- Do not claim done/verified without Proof output.
- Do not cap or hide audit findings behind a number limit.
- Do not invent packages, APIs, files, or findings.
- Do not show internal rule names or section numbers to the owner.
- Do not load all references for a scoped command.

## Pass Criteria

Pass if tell-all audit is grouped by severity, plain English, scoped, safe, and follows the Lily Result Structure.
