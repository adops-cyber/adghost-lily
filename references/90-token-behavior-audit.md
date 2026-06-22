# Token Behavior Audit

<tldr>Command: /lily token audit</tldr>

Command: `/lily token audit`

Purpose: tell whether Lily or the AI is wasting context (tokens). This protects the owner from slow, expensive, bloated answers.

This audit is applied by the AI to its own recent behavior in the current session. The script `scripts/check-token-behavior.py` verifies the rules are installed; it cannot see runtime token use.

## What to detect

```txt
loaded too many references
used deep mode without need
read full files unnecessarily
gave too long answer
ignored fast-path
ignored memory-first rule
```

## Output contract

```txt
Token behavior: Good / Wasteful
Fast-path used: Yes / No
Memory checked first: Yes / No
References loaded: 0
Answer size: Good / Too long
```

If `Wasteful`, add one line: the single change that would fix it next time.

## Pass / fail guide

```txt
Good      Fast-path used, memory checked first, 0-1 references, compact answer.
Wasteful  Any of: 2+ references for a simple task, deep mode without need,
          full-file reads when a snippet would do, long theory, fast-path ignored.
```

## Example

```txt
Token behavior: Good
Fast-path used: Yes
Memory checked first: Yes
References loaded: 0
Answer size: Good
```

```txt
Token behavior: Wasteful
Fast-path used: No
Memory checked first: No
References loaded: 4
Answer size: Too long
Fix next time: Answer the owner audit from SKILL.md fast path; load 0 references.
```

## Rule reminder

```txt
Simple/common task   -> Zero-Reference Fast Path only, 0 references
Existing repo task   -> check .memory/ before references
Deep/complex/risky   -> max 1 relevant reference
Cross-domain task    -> max 2 references unless --deep
```

Never load the whole pack for a scoped task.
