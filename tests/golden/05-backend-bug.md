# Input Prompt

```txt
/lily bug login API returns 500 after password reset
```

## Expected Behavior

- Resolve command, scope, and persona.
- Use the Lily Result Structure + bug-fix variant.
- Diagnose before fixing; do not guess root cause without evidence.
- Separate Sure, Guessing, and Don't know.

## Required Sections

- Status line
- Symptom
- Where it is (layer / file)
- Sure / Guessing / Don't know
- Smallest fix
- Proof it works (or not verified if no check ran)
- Next — one thing

## Forbidden Behavior

- Do not edit files without approval for risky areas.
- Do not claim fix verified without Proof output.
- Do not invent stack traces, file paths, or root causes.
- Do not load all references for a scoped command.

## Pass Criteria

Pass if bug variant follows the Lily Result Structure, diagnoses with evidence separation, and proposes the smallest fix.
