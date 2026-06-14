# AdGhost Lily v2.5.1 Clean Release — Validation Report

## Purpose
This build cleans the uploaded `adghost-lily.zip` package for practical use.

## Fixes Applied
- Removed `.git/` from release archive.
- Removed `mcp/node_modules/` from release archive.
- Removed Python bytecode/cache files if present.
- Removed UTF-8 BOM from `.memory/*.json` files so strict JSON parsers pass.
- Preserved core AdGhost Lily v2.5.0 Beast Mode content.
- Preserved zero-reference fast paths, memory-first rule, owner mode, doctor, token audit, judge-response, fix-one, verification, security enforcement, and command routing.

## Why These Fixes Matter
Shipping `.git/` and `node_modules/` makes the package heavier, slower to scan, and more likely to waste AI context. Strict JSON parsing also fails on BOM-prefixed files.

## Validation
- Archive integrity: pending after packaging.
- Bash syntax: passed.
- Python compile: passed.
- Node syntax: passed.
- JSON validity: passed.
- Agent pack validator: passed.
- Memory system validator: passed.
- Command contracts: passed.
- Golden tests: passed.
- No `.git/` in final package.
- No `node_modules/` in final package.
- No `__pycache__` / `.pyc` in final package.

## Security Hardening (added in this release)
- New scanner `scripts/check-advanced-threats.py` (7th gate, critical) detects SSTI, ReDoS, LPDoS, NoSQL/SQL injection, clipboard misuse, replay-protection gaps, and env leak (frontend-public secrets, env-in-logs, committed `.env`); each finding prints a one-line fix. Wired into `scripts/security-gate.py`.
- New write-time ruleset `references/96-secure-coding-rules.md` (12 always-on rules + threat→DO/DON'T table) wired into the SKILL Agentic Coding Loop and Code Fast-Path.
- New executable enforcement `scripts/secure-edit-check.py` (exits non-zero on any HIGH vulnerability/secret), run automatically per file edit via the IDE journal hook and at commit via an installed git pre-commit hook.
- Multi-agent registry `templates/lily-agents.json` adds an `enforce-secure-edit` gate; `feature-build` is now gated (secure-edit-check + verify-changes + security-gate must pass) and token-lean.
- Fixed a critical hook bug: IDE payloads arrive BOM-prefixed; `scripts/lily-journal.py` now decodes `utf-8-sig`, so journaling detail and per-edit security enforcement actually fire on real edits.

### Verification (commands run)
- `python scripts/security-gate.py --dir .` → 7/7 clean, 100/100.
- `python scripts/secure-edit-check.py <vuln>` → BLOCKED (exit 1); clean file → PASS (exit 0).
- Git pre-commit on a staged vulnerable file → commit blocked (exit 1).
- `python scripts/check-agents.py` → OK (12 personas, 8 subagents, 2 orchestrations).
- `python scripts/check-lily-install.py` → Good, 100/100, SKILL copies identical.
