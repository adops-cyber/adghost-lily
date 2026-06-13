# Security Quality

## Scope

security

## Severity

no-deploy

## What to Inspect

- no secrets committed
- authz on protected data
- safe uploads
- dependency verification
- rate limits for sensitive endpoints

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
