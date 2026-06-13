# AdGhost Lily v2.2 Validation Report

## Branding decision

- Human-facing name: **AdGhost Lily**
- Short prompt name: **Lily**
- Ultra-short alias: **AL**
- Package id: `adghost-lily`

## What changed

- Renamed the package from the long generic name to AdGhost Lily.
- Renamed skill directories to `adghost-lily`.
- Renamed Cursor/Ruler rule files to `adghost-lily`.
- Updated prompts so users can say `Use Lily` or `AL`.
- Added `docs/LILY_PROMPT_ALIASES.md`.
- Added `prompts/lily-prompts.md`.
- Updated install scripts, MCP package metadata, validator paths, and README.

## Validation performed

- Bash syntax check for shell scripts: passed.
- Python compile check for scripts: passed.
- Node syntax check for JS scripts: passed.
- JSON validation: passed.
- Setup-project smoke test: passed.
- Agent-pack validator: passed.
- Memory-system validator: passed.
- Secret scan: passed.
- Token-budget check: passed.

## Usage

Preferred prompt:

```txt
Use Lily. Identify the current stage, load only relevant docs, and guide me step by step.
```

Ultra-short prompt:

```txt
AL: continue from memory and show the next stage.
```
