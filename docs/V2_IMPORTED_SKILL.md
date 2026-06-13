<!-- Imported and integrated from uploaded v2.0 file: SKILL.md. Use as scoped reference, not always-loaded context. -->

# AdGhost Lily v2.0

> A portable, stage-gated AI skill pack for building production-grade software with any AI agent — zero hallucination, minimal tokens, maximum quality.

## Quick Start

```bash
# 1. Copy into your project
cp -r adghost-lily-v2.0/. ./your-project/

# 2. Run setup
./scripts/setup-project.sh

# 3. Start AI session
./scripts/ai-session-startup.sh

# 4. Tell your AI: "Start project lifecycle at stage 1"
```

## Core Principles

| Principle | Description |
|-----------|-------------|
| **Stage-Gated** | AI cannot skip stages. Must complete PRD before TRD. Must complete TRD before code. |
| **Anti-Hallucination** | Every package, API, and dependency is verified before use. No fake imports. |
| **Token-Budgeted** | Each stage has a max token budget. AI must stay within limits. |
| **Security-First** | Security gates block deployment. No exceptions. |
| **Memory-Aware** | Project context persists across sessions. AI never forgets architecture. |
| **Quality-Gated** | Code must pass lint, typecheck, tests, and security scan before commit. |
| **Observable** | Every action is logged, traced, and auditable. |
| **Design-Engineered** | UI/UX follows unified design system: Emil Kowalski + Hallmark + Impeccable. |

## 20-Stage Lifecycle

```
Stage 1  → Idea & Validation
Stage 2  → Product Requirements (PRD)
Stage 3  → Technical Requirements (TRD)
Stage 4  → User/App/System Flows
Stage 5  → Feature Scope & Prioritization
Stage 6  → UI/UX Design Spec (Unified Design System)
Stage 7  → Repo Structure Blueprint
Stage 8  → Backend Architecture
Stage 9  → API Design & Contracts
Stage 10 → Database Schema & Migrations
Stage 11 → Auth, Security & Permissions
Stage 12 → Frontend Implementation
Stage 13 → Website SEO/AEO/GEO & Conversion
Stage 14 → Testing & Quality Gates
Stage 15 → Performance & Accessibility
Stage 16 → Launch & Deployment
Stage 17 → Maintenance & Monitoring
Stage 18 → Scaling & Optimization
Stage 19 → Incident Response
Stage 20 → Final Audit & Handoff
```

## File Map

### Root System Files
- `README.md` — Entry point, quick start, compatibility matrix
- `SKILL.md` — This file — unified skill definition
- `AGENTS.md` — Root router for ALL AI agents
- `ANTI_HALLUCINATION.md` — 6 verification gates (packages, APIs, patterns, configs, paths, env vars)
- `TOKEN_BUDGET.md` — Per-stage token limits with progressive disclosure
- `QUALITY_GATES.md` — 7 enforced gates (syntax, lint, type safety, test, security, performance, accessibility)
- `SECURITY_GATES.md` — 10 security checkpoints
- `DEBUGGING_PROTOCOL.md` — Layer-specific decision trees (FE/BE/Infra/Security)
- `STAGE_ROUTER.md` — 20-stage workflow with deliverables and gates
- `MEMORY_SYSTEM.md` — 3-tier persistent memory (hot/session/deep)
- `CONVENTIONS.md` — Universal coding standards
- `CHANGE_TRACKING.md` — File registry system (prevents reading old files)

### Agent Configurations
- `.cursor/rules/` — Cursor IDE rules (stage-specific + design system)
- `.claude/rules/` — Claude Code rules
- `.codex/skills/` — Codex skill files
- `.github/instructions/` — GitHub Copilot instructions
- `.windsurfrules` — Windsurf rules
- `.clinerules/` — Cline rules
- `.roo/rules/` — Roo rules
- `.continue/rules/` — Continue rules

### References
- `references/ui-ux-design/UNIFIED_DESIGN_SYSTEM.md` — Complete merged design system
- `references/ui-ux-design/3D_MOTION_SYSTEM.md` — 3D animation tiers (CSS 3D, R3F, GSAP)
- `references/ui-ux-design/example-tokens.css` — Production-ready token template

### Scripts
- `scripts/setup-project.sh` — Initialize the entire system
- `scripts/ai-session-startup.sh` — MUST run at start of every session
- `scripts/update-file-registry.sh` — Update registry after ANY file change
- `scripts/check-file-before-read.sh` — AI runs this BEFORE reading any file
- `scripts/run-impact-analysis.sh` — Find affected files after architecture changes
- `scripts/save-session-handoff.sh` — Save state at end of session
- `scripts/verify-package.sh` — Verify npm/pypi/cargo packages (anti-hallucination)
- `scripts/design-detect.sh` — 50-rule anti-pattern detector (41 base + 9 3D)

### Hooks
- `.hooks/pre-commit.sh` — 7 quality gates before commit

### Templates
- `templates/tokens.css` — Design tokens template (OKLCH system)

### Memory
- `.memory/file-registry.json` — File change registry
- `.memory/change-log.json` — Change history
- `.memory/shadow-index.json` — Logical file mapping
- `.memory/session-handoff.json` — Session state
- `.memory/current-stage.json` — Stage tracker
- `.memory/hot-memory.json` — Active context

## AI Agent Behavior

```
1. DETECT STAGE → Read .memory/current-stage.json
2. LOAD RELEVANT CONTEXT → Hot memory + current stage reference
3. VERIFY BEFORE ACTING → Package exists? API real? Pattern verified?
4. FOLLOW CONVENTIONS → Naming, structure, error handling
5. WRITE CODE → Small functions, proper types, error handling, a11y
6. RUN QUALITY GATES → Syntax → Lint → Type Safety → Tests → Security → Performance → Accessibility
7. UPDATE MEMORY → Save patterns, bugs, decisions
8. SUGGEST NEXT STEP → Based on STAGE_ROUTER.md
```

## Design System Integration

When building UI:
```
1. Pick Genre → Editorial (default) / Modern-Minimal / Atmospheric / Playful
2. Pick Macrostructure → 21 options, never repeat last
3. Pick Theme → 22 options, must differ on 1+ axis
4. Lock Tokens → No inline colors/fonts
5. Handle 8 States → default, hover, focus, active, disabled, loading, error, success
6. Apply Animation Rules → Decision framework, custom easing, performance
7. Run Anti-Pattern Detector → 50 rules (41 base + 9 3D)
8. Pre-Emit Critique → Score 1-5 on 6 axes
```

## 3D Decision Tree

```
Card flips, tilts, depth? → CSS 3D + Framer Motion (~30KB)
Product models, scenes? → R3F + Three.js (~200KB+)
Scroll-driven narrative? → GSAP + ScrollTrigger (~80KB)
```

## License
MIT — Use freely, modify as needed.
