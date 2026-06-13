# Using Lily on Existing Repos

Existing repos start in audit/recovery mode.

## First steps

```bash
bash scripts/generate-repo-map.sh . REPO_MAP.md
bash scripts/generate-route-map.sh . ROUTE_MAP.md
bash scripts/generate-dependency-map.sh . DEPENDENCY_MAP.md
```

Then prompt:

```txt
/lily audit repo
Mode: read-only. Use the generated maps. Do not modify files.
```

## Correct flow

```txt
map → audit → gap report → plan → approve → fix → verify → handoff
```

## What Lily should create first

- `REPO_MAP.md`
- missing PRD/TRD drafts if needed
- API/DB/security docs if missing
- memory files
- PRP for the first approved fix/feature

## Do not let AI do this first

- rewrite whole repo;
- rename folders;
- install packages;
- edit auth/database/deploy;
- delete files;
- claim tests passed without evidence.
