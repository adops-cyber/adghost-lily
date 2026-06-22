#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-.}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

mkdir -p "$TARGET/skills" "$TARGET/.claude/skills" "$TARGET/.cursor/skills" "$TARGET/.cursor/rules" "$TARGET/.codex/skills"
# Canonical skill (source of truth) plus per-editor mirrors
cp -R "$ROOT_DIR/skills/adghost-lily" "$TARGET/skills/"
cp -R "$ROOT_DIR/skills/adghost-lily" "$TARGET/.claude/skills/"
cp -R "$ROOT_DIR/skills/adghost-lily" "$TARGET/.cursor/skills/"
cp -R "$ROOT_DIR/skills/adghost-lily" "$TARGET/.codex/skills/"
cp "$ROOT_DIR/.cursor/rules/adghost-lily.mdc" "$TARGET/.cursor/rules/"
cp "$ROOT_DIR/AGENTS.md" "$TARGET/AGENTS.md"
cp "$ROOT_DIR/CLAUDE.md" "$TARGET/CLAUDE.md"

# Version metadata (doctor checks heading <-> VERSION consistency)
[ -f "$ROOT_DIR/VERSION" ]   && cp "$ROOT_DIR/VERSION"   "$TARGET/VERSION"
[ -f "$ROOT_DIR/README.md" ] && cp "$ROOT_DIR/README.md" "$TARGET/README.md"

# --- Operational files (required by SKILL.md) ---

# Scripts — the toolchain SKILL.md calls
[ -d "$ROOT_DIR/scripts" ] && cp -R "$ROOT_DIR/scripts" "$TARGET/scripts"

# References — stage-router docs loaded on --deep
[ -d "$ROOT_DIR/references" ] && cp -R "$ROOT_DIR/references" "$TARGET/references"

# Templates — response scorecards, memory templates, agent registry
[ -d "$ROOT_DIR/templates" ] && cp -R "$ROOT_DIR/templates" "$TARGET/templates"

# Memory — init only if missing
if [ ! -f "$TARGET/.memory/hot-memory.md" ]; then
  mkdir -p "$TARGET/.memory"
  MEMORY_TMPL="$ROOT_DIR/templates/memory/CLAUDE_MEMORY.md"
  [ -f "$MEMORY_TMPL" ] && cp "$MEMORY_TMPL" "$TARGET/.memory/hot-memory.md"
fi

# Multi-editor agent configs
[ -f "$ROOT_DIR/ANTIGRAVITY.md" ] && cp "$ROOT_DIR/ANTIGRAVITY.md" "$TARGET/ANTIGRAVITY.md"
[ -f "$ROOT_DIR/GEMINI.md" ] && cp "$ROOT_DIR/GEMINI.md" "$TARGET/GEMINI.md"

# Wire IDE hooks
[ -f "$TARGET/scripts/setup-hooks.py" ] && python3 "$TARGET/scripts/setup-hooks.py" 2>/dev/null || true

echo "Installed AdGhost Lily into: $TARGET"
echo "  Skills:     .claude/skills, .cursor/skills, .codex/skills"
echo "  Scripts:    scripts/"
echo "  References: references/"
echo "  Templates:  templates/"
echo "  Memory:     .memory/hot-memory.md"
echo ""
echo "Run '/lily doctor' to verify the installation."
