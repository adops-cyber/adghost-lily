# Start Here — AdGhost Lily


## Token-saving default

For most work, start with one of these:

```txt
/lily doctor
/lily owner audit
/lily audit repo --simple --no-fix
/lily audit ui --simple --no-fix
/lily bug <issue> --diagnose-first
/lily handoff
```

Lily should check `.memory/` / `.skill/memory/` before loading any reference file. Common tasks should use `SKILL.md` fast paths first and load references only for `--deep`, formal docs, or risky work.

## Non-technical owners

If you do not write code, read `docs/FOR_NON_TECHNICAL_OWNERS.md` and use:

```txt
/lily doctor          Is Lily installed correctly?
/lily owner audit     Score my project /100 + what to fix.
/lily token audit     Is the AI wasting tokens?
/lily judge-response  Was the AI's answer good or bad?
/lily fix-one         Fix one thing, safely.
```

No-Overwhelm rule: with `--simple` or owner mode, Lily shows at most 5 issues, skips deep theory, and always gives one next action.


AdGhost Lily is a low-token AI software-building workflow. It helps AI builders plan, audit, build, debug, secure, test, and hand off projects without randomly loading everything.

## Use these commands first

```txt
/lily start
/lily audit repo
/lily audit ui
/lily audit backend
/lily prd
/lily trd
/lily prp <feature>
/lily bug <issue>
/lily handoff
```

Short alias:

```txt
/al audit ui
/al bug login 500
```

## New project flow

```txt
start → PRD → TRD → flow → repo blueprint → PRP → build → test → launch → handoff
```

## Existing repo flow

```txt
map repo → audit → gap report → PRP/fix plan → approved changes → verify → handoff
```

## Token rule

Lily should load only what is needed:

```txt
command router + execution contract + 1-3 domain references + memory only if useful
```

If an AI loads all files, it is using Lily incorrectly.
