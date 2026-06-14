<!-- Imported and integrated from uploaded v2.0 file: COMPLETE_REFERENCE.md. Use as scoped reference, not always-loaded context. -->


# 📦 PROJECT LIFECYCLE ENGINEERING SKILL v2.0
# COMPLETE FILE REFERENCE & SUMMARY
# ============================================================

## 📊 OVERALL STATS

| Metric | Value |
|--------|-------|
| Total Files | 28 |
| Total Directories | 12 |
| Total Size | 207,037 bytes (202.2 KB) |
| Core System Files | 13 |
| Agent Config Files | 4+ per agent |
| Reference Documents | 3 |
| Scripts | 9 |
| Templates | 1 |
| Hooks | 1 |

## 📁 COMPLETE FILE MAP — WHAT EACH FILE DOES


📁 .claude/

📁   rules/

📁     ui-ux/
  📄 3d-motion-system.md                           4,164 bytes     → Claude rule — 3D enforcement for Claude Code
  📄 unified-design-system.md                      6,132 bytes     → Claude rule — same enforcement for Claude Code

📁 .cursor/

📁   rules/

📁     ui-ux/
  📄 00-unified-design-system.mdc                  6,800 bytes     → Cursor rule — enforces all 50 anti-patterns, animation rules, structural picks
  📄 10-3d-motion-system.mdc                       3,330 bytes     → Cursor rule — 3D decision table, Framer Motion 3D, R3F setup, GSAP scroll

📁 .hooks/
  📄 pre-commit.sh                                 4,952 bytes     → 7 quality gates — runs before every commit (syntax, lint, types, tests, security, perf, a11y)

📁 .memory/
  📄 ANTI_HALLUCINATION.md                         5,841 bytes     → 6 verification gates — prevents fake packages, fake APIs, fake syntax, fake configs, fake paths, fake env vars
  📄 CHANGE_TRACKING.md                            16,251 bytes    → File registry system — prevents AI from reading old/deprecated files after user changes
  📄 CONVENTIONS.md                                10,580 bytes    → Universal coding standards — naming, structure, error handling, TypeScript strict rules, a11y
  📄 DEBUGGING_PROTOCOL.md                         7,913 bytes     → Layer-specific decision trees — FE/BE/Infra/Security debug paths with never-guess rules
  📄 MEMORY_SYSTEM.md                              6,766 bytes     → 3-tier persistent memory — Hot (500 tokens), Session (2K), Deep (5K) with auto-save and compression
  📄 QUALITY_GATES.md                              6,020 bytes     → 7 enforced gates — Syntax, Lint, Type Safety, Test, Security, Performance, Accessibility
  📄 README.md                                     6,559 bytes     → Entry point — quick start guide, compatibility matrix for all AI agents, stage overview
  📄 SECURITY_GATES.md                             6,938 bytes     → 10 security checkpoints — Secrets, Auth, Authorization, Input Validation, API, DB, Dependencies, File Upload, SSRF, Monitoring
  📄 SKILL.md                                      6,117 bytes     → Unified skill definition — the single source of truth for what this skill does
  📄 STAGE_ROUTER.md                               11,332 bytes    → 20-stage workflow — from Idea to Final Audit with deliverables, budgets, and gates for each
  📄 TOKEN_BUDGET.md                               3,762 bytes     → Per-stage token limits (6K-15K) — prevents token waste with progressive disclosure strategy

📁 references/

📁   ui-ux-design/
  📄 3D_MOTION_SYSTEM.md                           14,488 bytes    → 3D animation tiers — CSS 3D + Framer Motion, R3F + Three.js, GSAP + ScrollTrigger
  📄 UNIFIED_DESIGN_SYSTEM.md                      31,989 bytes    → Complete merged design system — Emil Kowalski (animation) + Hallmark (structure) + Impeccable (anti-slop)
  📄 example-tokens.css                            6,162 bytes     → Production-ready OKLCH token template with dark mode and reduced motion

📁 scripts/
  📄 ai-session-startup.sh                         3,836 bytes     → MUST run at START of every AI session — reads handoff, registry, recent changes
  📄 check-file-before-read.sh                     3,056 bytes     → AI runs this BEFORE reading any file — checks if deprecated/deleted/active
  📄 design-detect.sh                              5,290 bytes     → 50-rule anti-pattern detector — scans code for design slop (41 base + 9 3D)
  📄 run-impact-analysis.sh                        4,870 bytes     → Finds affected files after architecture changes — prevents missed updates
  📄 save-session-handoff.sh                       3,090 bytes     → Save state at END of session — records progress, warnings, recommendations
  📄 setup-project.sh                              3,537 bytes     → Initialize the ENTIRE tracking system — creates .memory/, registry, change log, stage tracker
  📄 update-file-registry.sh                       5,150 bytes     → Update registry after ANY file change — tracks created/modified/deprecated/deleted
  📄 verify-package.sh                             5,950 bytes     → Verify npm/pypi/cargo/go packages exist — prevents fake package hallucination

📁 templates/
  📄 tokens.css                                    6,162 bytes     → Design tokens template — OKLCH colors, fluid typography, 4pt spacing, custom easing, z-index


## 🎯 HOW EACH MAJOR COMPONENT WORKS

### 1. ANTI-HALLUCINATION SYSTEM
**Problem:** AI invents fake packages, APIs, syntax  
**Solution:** 6 verification gates — verify before use  
**Files:** ANTI_HALLUCINATION.md, scripts/verify-package.sh  
**Usage:** Run `./scripts/verify-package.sh react` before installing anything

### 2. TOKEN BUDGET SYSTEM
**Problem:** AI wastes tokens loading irrelevant files  
**Solution:** Per-stage limits (6K-15K) with progressive disclosure  
**Files:** TOKEN_BUDGET.md  
**Usage:** AI loads only current stage reference (~2K tokens) not entire skill (~50K)

### 3. QUALITY GATES
**Problem:** Code ships with errors, no tests, security holes  
**Solution:** 7 non-negotiable gates before commit  
**Files:** QUALITY_GATES.md, .hooks/pre-commit.sh  
**Usage:** Pre-commit hook runs automatically, blocks commit if any gate fails

### 4. SECURITY GATES
**Problem:** Security is an afterthought  
**Solution:** 10 absolute blockers — no deploy if any fail  
**Files:** SECURITY_GATES.md, scripts/check-*-security.py  
**Usage:** Run `python3 scripts/security-gate.py --dir <app-source> --strict` before deployment

### 5. CHANGE TRACKING
**Problem:** AI reads old files after user changes them  
**Solution:** File registry tracks every change with status (active/deprecated/deleted)  
**Files:** CHANGE_TRACKING.md, scripts/update-file-registry.sh, .memory/file-registry.json  
**Usage:** AI checks registry before reading ANY file

### 6. MEMORY SYSTEM
**Problem:** AI forgets architecture, bugs, decisions across sessions  
**Solution:** 3-tier memory with auto-save and compression  
**Files:** MEMORY_SYSTEM.md, .memory/*  
**Usage:** Auto-saves every 30 min, loads on session startup

### 7. UNIFIED DESIGN SYSTEM
**Problem:** AI-generated UI looks generic, template-like, "slop"  
**Solution:** Merged Emil Kowalski + Hallmark + Impeccable into one system  
**Files:** UNIFIED_DESIGN_SYSTEM.md, 3D_MOTION_SYSTEM.md, tokens.css  
**Usage:** Pick genre → macrostructure → theme → lock tokens → 8 states → animate → critique

### 8. 3D MOTION SYSTEM
**Problem:** User wants 3D but AI doesn't know which tool to use  
**Solution:** 3-tier decision tree — CSS 3D, R3F, GSAP  
**Files:** 3D_MOTION_SYSTEM.md  
**Usage:** Card flips → Framer Motion 3D. Product models → R3F. Scroll narrative → GSAP.

## 🤖 AGENT COMPATIBILITY

| Agent | Config File | How It Loads |
|-------|-------------|--------------|
| Claude Code | `.claude/rules/` | Auto-loads SKILL.md + stage rules |
| Cursor | `.cursor/rules/*.mdc` | Auto-loads MDC files |
| Codex | `.codex/skills/` | Auto-loads SKILL.md |
| GitHub Copilot | `.github/instructions/` | Auto-loads copilot-instructions.md |
| Windsurf | `.windsurfrules` | Auto-loads |
| Cline | `.clinerules/` | Auto-loads |
| Roo | `.roo/rules/` | Auto-loads |
| Continue | `.continue/rules/` | Auto-loads |

## 📋 QUICK REFERENCE: MOST IMPORTANT COMMANDS

```bash
# Initialize system in your project
./scripts/setup-project.sh

# Start AI session (run this FIRST every time)
./scripts/ai-session-startup.sh

# Check if file is safe to read (AI runs this automatically)
./scripts/check-file-before-read.sh src/auth/session.ts

# Update registry after file change
./scripts/update-file-registry.sh src/auth/session.ts created "New auth system"

# Run anti-pattern detector
./scripts/design-detect.sh src/

# Run full security audit
python3 scripts/security-gate.py --dir . --strict

# Save session before ending
./scripts/save-session-handoff.sh "Implemented auth, need API updates"
```

## 🏗️ ARCHITECTURE: HOW IT ALL CONNECTS

```
User Request
    │
    ▼
[STAGE_ROUTER] → Detect current stage
    │
    ▼
[MEMORY_SYSTEM] → Load hot memory + relevant deep memory
    │
    ▼
[ANTI_HALLUCINATION] → Verify packages, APIs, patterns
    │
    ▼
[CHANGE_TRACKING] → Check file registry before reading
    │
    ▼
[UNIFIED DESIGN SYSTEM] → Pick genre, macrostructure, theme, tokens
    │
    ▼
[CONVENTIONS] → Follow naming, structure, error handling
    │
    ▼
Code Generation
    │
    ▼
[QUALITY_GATES] → Syntax → Lint → Types → Tests → Security → Perf → A11y
    │
    ▼
[SECURITY_GATES] → 10 security checkpoints
    │
    ▼
[CHANGE_TRACKING] → Update registry, log changes
    │
    ▼
[MEMORY_SYSTEM] → Save patterns, bugs, decisions
    │
    ▼
Suggest Next Stage
```

## ✅ WHAT v2.0 SOLVES THAT v1.7 DIDN'T

| Problem | v1.7 | v2.0 |
|---------|------|------|
| AI reads old files after changes | No tracking | File registry + change log |
| Fake packages/APIs | Basic warning | 6 verification gates + verify script |
| Token waste | General advice | Per-stage budgets + progressive disclosure |
| Code quality | Testing mention | 7 enforced gates |
| Security | References only | 10 executable gates |
| UI looks generic | No design system | 50-rule anti-pattern detector + 22 themes |
| 3D websites | Not covered | 3-tier decision tree (CSS/R3F/GSAP) |
| Animation | Basic rules | Full physics, springs, performance |
| Accessibility | Not mentioned | Mandatory a11y gate |
| Session continuity | 2-tier memory | 3-tier with auto-save + handoff |

## 🚀 NEXT STEPS FOR USER

1. Download the ZIP below
2. Extract into your project: `cp -r skill/. ./my-project/`
3. Run: `./scripts/setup-project.sh`
4. Tell your AI: "Start project lifecycle at stage 1"
5. The AI will follow the full 20-stage workflow with all gates and checks

