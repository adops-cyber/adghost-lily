# PRP Prompts

## Generate PRP from a feature request

```txt
Lily: create a PRP for this feature.
Do not code yet.
Use repo map and memory if available.
Include files to inspect/change, implementation steps, tests, verification commands, rollback, and unknowns.
Feature: [describe feature]
```

## Execute approved PRP

```txt
Lily: execute this approved PRP.
Follow the execution contract.
Do not expand scope.
Verify changes and update memory/handoff.
```

## PRP for existing bug

```txt
Lily: create a bug-fix PRP.
First identify affected layer and evidence.
Do not guess root cause.
Include smallest safe fix and regression test.
Bug: [describe issue]
```

## PRP review

```txt
Lily: review this PRP before implementation.
Check missing context, risk, package verification, security, tests, rollback, and scope creep.
```
