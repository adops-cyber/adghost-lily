# v2.0 Import Audit and v2.1 Integration Map

Uploaded v2.0 contained 29 files. All 29 were audited and used in v2.1. Files were not merged blindly; scripts were repaired, large docs were scoped, and overlapping root docs became references to preserve low-token behavior.

## File-by-file map

| Uploaded v2.0 file | v2.1 action |
|---|---|
| `.claude/rules/ui-ux/3d-motion-system.md` | Integrated directly as UI/UX design-system reference/rule/template. |
| `.claude/rules/ui-ux/unified-design-system.md` | Integrated directly as UI/UX design-system reference/rule/template. |
| `.cursor/rules/ui-ux/00-unified-design-system.mdc` | Integrated directly as UI/UX design-system reference/rule/template. |
| `.cursor/rules/ui-ux/10-3d-motion-system.mdc` | Integrated directly as UI/UX design-system reference/rule/template. |
| `.hooks/pre-commit.sh` | Reimplemented safely and included under `scripts/` or `.hooks/` with syntax/runtime fixes. |
| `ANTI_HALLUCINATION.md` | Integrated as `references/68-anti-hallucination-protocol-v2.md`. |
| `CHANGE_TRACKING.md` | Integrated as `references/70-change-tracking-file-registry.md`. |
| `COMPLETE_REFERENCE.md` | Integrated as `docs/V2_IMPORTED_COMPLETE_REFERENCE.md`. |
| `CONVENTIONS.md` | Integrated as `references/76-universal-coding-conventions.md`. |
| `DEBUGGING_PROTOCOL.md` | Integrated as `references/69-ai-debugging-protocol-v2.md`. |
| `MEMORY_SYSTEM.md` | Integrated as `references/74-memory-system-v2.md`. |
| `QUALITY_GATES.md` | Integrated as `references/72-quality-gates-v2.md`. |
| `README.md` | Integrated as `docs/V2_IMPORTED_README.md`. |
| `SECURITY_GATES.md` | Integrated as `references/73-security-gates-v2.md`. |
| `SKILL.md` | Integrated as `docs/V2_IMPORTED_SKILL.md`. |
| `STAGE_ROUTER.md` | Integrated as `references/75-stage-router-20-stage.md`. |
| `TOKEN_BUDGET.md` | Integrated as `references/71-token-budget-v2.md`. |
| `references/ui-ux-design/3D_MOTION_SYSTEM.md` | Integrated directly as UI/UX design-system reference/rule/template. |
| `references/ui-ux-design/UNIFIED_DESIGN_SYSTEM.md` | Integrated directly as UI/UX design-system reference/rule/template. |
| `references/ui-ux-design/example-tokens.css` | Integrated directly as UI/UX design-system reference/rule/template. |
| `scripts/ai-session-startup.sh` | Reimplemented safely and included under `scripts/` or `.hooks/` with syntax/runtime fixes. |
| `scripts/check-file-before-read.sh` | Reimplemented safely and included under `scripts/` or `.hooks/` with syntax/runtime fixes. |
| `scripts/design-detect.sh` | Reimplemented safely and included under `scripts/` or `.hooks/` with syntax/runtime fixes. |
| `scripts/run-impact-analysis.sh` | Reimplemented safely and included under `scripts/` or `.hooks/` with syntax/runtime fixes. |
| `scripts/save-session-handoff.sh` | Reimplemented safely and included under `scripts/` or `.hooks/` with syntax/runtime fixes. |
| `scripts/setup-project.sh` | Reimplemented safely and included under `scripts/` or `.hooks/` with syntax/runtime fixes. |
| `scripts/update-file-registry.sh` | Reimplemented safely and included under `scripts/` or `.hooks/` with syntax/runtime fixes. |
| `scripts/verify-package.sh` | Reimplemented safely and included under `scripts/` or `.hooks/` with syntax/runtime fixes. |
| `templates/tokens.css` | Integrated directly as UI/UX design-system reference/rule/template. |

## Audit findings

- Shell syntax: all uploaded `.sh` files passed `bash -n`.
- Runtime issue fixed: uploaded `scripts/verify-package.sh` used a string as an array in Node parsing (`const data = ""` then `data.push(...)`). v2.1 rewrites package parsing safely.
- Safety issue fixed: uploaded registry/session scripts interpolated shell variables into inline Node. v2.1 uses Python with argv and JSON serialization to avoid quote/newline breakage.
- Release hygiene fixed: removed generated `__pycache__` and `.pyc` files from inherited v1.7.
- Token discipline preserved: large design/security/memory/change-tracking references are scoped and not always-loaded.
- UI/UX upgrade added: unified design system, 3D motion system, design tokens, Cursor/Claude UI rules, and design anti-pattern detector.
- Change-tracking upgrade added: file registry, shadow index, impact analysis, session startup/handoff, package verification, and pre-read file check.

## Additional v2.1 token-budget correction

The uploaded Cursor/Claude UI rule files were useful but too large for always/scoped rule budgets. v2.1 preserves their full content under `references/ui-ux-design/agent-rules/` and replaces the agent rule locations with compact routers. This keeps all uploaded material available without forcing every design session to load oversized rule files.
