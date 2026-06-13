# Backend Quality

## Scope

backend/API

## Severity

error

## What to Inspect

- validation at boundaries
- clear service boundaries
- consistent error format
- logging without secret leaks
- tests for critical flows

## Bad Patterns

- undocumented behavior;
- inconsistent patterns;
- hidden assumptions;
- missing tests for critical paths;
- AI claims verification without commands/results.

## Pass Criteria

All critical items are either implemented, documented, or explicitly tracked as accepted risk.

## Suggested Fix

Create the smallest plan or PRP that closes the highest-risk gap first.
