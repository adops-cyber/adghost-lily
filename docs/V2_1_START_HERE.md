# v2.1 Start Here — AI Builder Usage

This package upgrades v1.7 with all 29 useful files from the uploaded v2.0 package while keeping the original objective: better AI-builder results with less token waste.

## Recommended workflow
1. Run `./scripts/setup-project.sh` inside the project.
2. Run `./scripts/ai-session-startup.sh` at the start of each AI session.
3. Identify current stage with `references/75-stage-router-20-stage.md`.
4. Load only the relevant reference from `references/67-doc-reference-map.md` and `references/00-index.md`.
5. For UI/design work, load `references/ui-ux-design/UNIFIED_DESIGN_SYSTEM.md` only when needed.
6. For 3D/motion work, load `references/ui-ux-design/3D_MOTION_SYSTEM.md` only when needed.
7. Before installing dependencies, run `./scripts/verify-package.sh <package> <registry>`.
8. Before fixing bugs, search memory and consult PRD/TRD/API/DB/security docs.
9. After changing files, run `./scripts/update-file-registry.sh <file> modified "reason"`.
10. End sessions with `./scripts/save-session-handoff.sh "summary"`.

## Low-token rule
Root files route. References teach. Memory recalls. Scripts verify. Do not load everything.
