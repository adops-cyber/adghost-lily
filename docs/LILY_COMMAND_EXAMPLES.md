# Lily Command Examples

## Full existing repo recovery

```txt
/al audit repo
Mode: read-only. Generate repo health report and cleanup plan.
```

Then:

```txt
/al prp first-cleanup-pass
Create a PRP for the highest-priority safe cleanup only.
```

## UI redesign without chaos

```txt
/al audit ui dashboard
Do not edit files. Show problems first.
```

Then:

```txt
/al redesign dashboard --from-audit --plan-only
```

## Bug workflow

```txt
/al bug auth redirect loop
Diagnose first, search memory, inspect relevant files, and propose smallest safe fix.
```
