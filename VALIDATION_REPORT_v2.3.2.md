# Validation Report — AdGhost Lily v2.3.2 Zero-Reference Fast Paths

## Purpose

v2.3.2 tightens token discipline for non-technical users and existing repos.

## Changes validated

- `SKILL.md` now uses fast-path first.
- Existing repo rule is memory-first: `.memory/` → `.skill/memory/` → handoff/session → README/architecture → references only if needed.
- Common commands can run without references:
  - `/lily owner audit`
  - `/lily audit repo --simple`
  - `/lily audit repo`
  - `/lily audit ui`
  - `/lily audit frontend`
  - `/lily audit backend`
  - `/lily audit security`
  - `/lily bug <issue>`
  - `/lily prp <feature>`
  - `/lily handoff`
  - `/lily next`
- Command table is tightened around fast-path/reference policy.
- Compact agent routers no longer force command-router reference loading by default.
- Owner-mode scorecard exists for non-technical users.

## Validation checklist

- Bash syntax: pass
- Python compile: pass
- Node syntax: pass
- JSON validity: pass
- Agent pack validator: pass
- Memory system validator: pass
- Secret scan: pass
- Command contract validator: pass
- Golden test validator: pass
- Archive extraction check: pass

## Release verdict

Use v2.3.2 as the low-token release candidate. It is better than v2.3.1 for existing repos and non-technical users because most common tasks no longer require loading reference files.
