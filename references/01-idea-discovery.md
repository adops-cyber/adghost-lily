# 01 — Idea Discovery Checklist

<tldr>Turn a vague idea into a clear project definition before wasting time on design or code.</tldr>

## Goal

Turn a vague idea into a clear project definition before wasting time on design or code.

## Questions

- What problem does this solve?
- Who feels this problem strongly enough to use the product?
- Is the user problem urgent, frequent, expensive, or painful?
- What is the one primary action the user must take?
- What is the business goal?
- What is the measurable success metric?
- What must not be built in version 1?
- What can be faked/manual before automation?
- What will make the project fail?

## Output

```md
# Idea Brief

Project name:
Project type:
Target user:
Problem:
Why now:
Primary user action:
Core value:
Monetization/value model:
Version 1 scope:
Non-goals:
Main risks:
Next artifact: PRD
```

## Prompt

```md
Analyze this software idea strictly.
Idea: [describe]
Target users: [users]
Goal: [goal]
Current assumptions: [assumptions]

Tell me:
1. whether the idea is clear or confused;
2. the real user problem;
3. the smallest useful version 1;
4. what should not be built yet;
5. major risks;
6. the next step before coding.
```
