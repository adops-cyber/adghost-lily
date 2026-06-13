<!-- Imported and integrated from uploaded v2.0 file: README.md. Use as scoped reference, not always-loaded context. -->

# 🏗️ AdGhost Lily v2.0

> **A portable, stage-gated AI skill pack for building production-grade software with any AI agent — zero hallucination, minimal tokens, maximum quality.**

## What This Is

This is an **AI Software Operating System**. It transforms chat-based AI builders (Claude Code, Cursor, Codex, Copilot, Windsurf, Cline, Roo, Continue, Gemini CLI) from random code generators into disciplined senior engineers.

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

## Quick Start

```bash
# 1. Copy this repo into your project
cp -r adghost-lily-v2.0/. ./your-project/

# 2. Run setup
./scripts/setup-project.sh

# 3. Start with stage 1
# Tell your AI: "Start project lifecycle at stage 1 - Idea Discussion"
```

## Stage Router (The Heart)

```
Stage 1  → Idea & Validation
Stage 2  → Product Requirements (PRD)
Stage 3  → Technical Requirements (TRD)
Stage 4  → User/App/System Flows
Stage 5  → Feature Scope & Prioritization
Stage 6  → UI/UX Design Spec
Stage 7  → Repo Structure Blueprint ← NEW GATE
Stage 8  → Backend Architecture
Stage 9  → API Design & Contracts
Stage 10 → Database Schema & Migrations
Stage 11 → Auth, Security & Permissions
Stage 12 → Frontend Implementation
Stage 13 → Website SEO/AEO/GEO & Conversion ← NEW
Stage 14 → Testing & Quality Gates ← ENHANCED
Stage 15 → Performance & Accessibility ← NEW
Stage 16 → Launch & Deployment
Stage 17 → Maintenance & Monitoring
Stage 18 → Scaling & Optimization
Stage 19 → Incident Response ← NEW
Stage 20 → Final Audit & Handoff
```

## AI Agent Compatibility

| Agent | Config File | Load Method |
|-------|-------------|-------------|
| Claude Code | `.claude/skills/*/SKILL.md` | Auto-load |
| Cursor | `.cursor/rules/*.mdc` | Auto-load |
| Codex | `.codex/skills/*/SKILL.md` | Auto-load |
| GitHub Copilot | `.github/copilot-instructions.md` | Auto-load |
| Gemini CLI | `GEMINI.md` | Manual reference |
| Windsurf | `.windsurfrules` | Auto-load |
| Cline | `.clinerules/` | Auto-load |
| Roo | `.roo/rules/` | Auto-load |
| Continue | `.continue/rules/` | Auto-load |

## File Map

```
AGENTS.md              → Root router for ALL agents
SKILL.md               → Unified skill definition (portable)
ANTI_HALLUCINATION.md  → Verification protocols
TOKEN_BUDGET.md        → Per-stage token limits
QUALITY_GATES.md       → Code quality enforcement
SECURITY_GATES.md      → Security checkpoint system
DEBUGGING_PROTOCOL.md  → AI debugging decision tree
MEMORY_SYSTEM.md       → Persistent project memory
CONVENTIONS.md         → Universal coding standards
STAGE_ROUTER.md        → Stage detection & routing

references/            → 70+ detailed reference docs
templates/             → Production-ready templates
scripts/               → Automated checks & gates
prompts/               → Stage-specific AI prompts
docs/                  → Strategy & architecture docs
examples/              → Real-world examples
.gates/                → Quality gate configurations ← NEW
.hooks/                → Pre-commit & CI hooks ← NEW


---

## 🎨 UI/UX Design System (NEW in v2.0)

The v2.0 skill now includes a **Unified UI/UX Design System** that merges three world-class design philosophies into one coherent system:

| Source | Contribution |
|--------|-------------|
| **Emil Kowalski** (animations.dev) | Animation physics, spring interactions, performance rules, clip-path mastery |
| **Hallmark** | Anti-slop structural variety, 21 macrostructures, 22 themes, diversification rules |
| **Impeccable** (pbakaus) | 41 deterministic anti-pattern detectors, OKLCH color system, tinted neutrals |

### What's Included

- **41 Anti-Pattern Rules** — Deterministic detectors that AI must never emit (banned fonts, colors, layouts, motion, content)
- **Animation Decision Framework** — 4 questions before any animation (frequency, purpose, easing, duration)
- **21 Macrostructures** — Complete page shapes from Specimen to Terminal
- **22 Named Themes** — OKLCH palettes + font pairings with diversification rules
- **8-State Component Discipline** — Every interactive element handles default, hover, focus, active, disabled, loading, error, success
- **Locked Tokens System** — No inline colors or fonts, everything references named tokens
- **Custom Easing Curves** — `cubic-bezier(0.23, 1, 0.32, 1)` for UI, never built-in `ease-in`
- **Pre-Emit Self-Critique** — Score 1-5 on Philosophy, Hierarchy, Execution, Specificity, Restraint, Variety

### Key Files

```
references/ui-ux-design/
├── UNIFIED_DESIGN_SYSTEM.md      # Complete merged system
└── example-tokens.css            # Production-ready token template

.cursor/rules/ui-ux/
└── 00-unified-design-system.mdc  # Cursor rule file

.claude/rules/ui-ux/
└── unified-design-system.md      # Claude rule file

scripts/
└── design-detect.sh              # 41-rule anti-pattern detector

templates/
└── tokens.css                    # Design tokens template
```

### Usage

```bash
# Run anti-pattern detector
./scripts/design-detect.sh src/

# Check specific file
./scripts/design-detect.sh src/components/Button.tsx

# Output as JSON
./scripts/design-detect.sh src/ --json
```

### Design Commands (from Impeccable)

```
/design init      → Setup design system
/design craft     → Full shape-then-build
/design audit     → Quality review
/design polish    → Final pass
/design bolder    → Amplify design
/design animate   → Add purposeful motion
/design typeset   → Fix typography
/design layout    → Fix composition
```

### Example Output Stamp

```css
/* Unified Design System v2.0
 * Macrostructure: Marquee Hero
 * Theme: Studio (forest-green accent)
 * Genre: Editorial
 * pre-emit critique: P5 H4 E5 S4 R5 V5
 * Anti-patterns: 41/41 pass
 */
```

---

