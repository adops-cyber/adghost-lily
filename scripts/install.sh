#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-.}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

mkdir -p "$TARGET/.claude/skills" "$TARGET/.cursor/skills" "$TARGET/.cursor/rules" "$TARGET/.codex/skills"
cp -R "$ROOT_DIR/skills/adghost-lily" "$TARGET/.claude/skills/"
cp -R "$ROOT_DIR/skills/adghost-lily" "$TARGET/.cursor/skills/"
cp -R "$ROOT_DIR/skills/adghost-lily" "$TARGET/.codex/skills/"
cp "$ROOT_DIR/.cursor/rules/adghost-lily.mdc" "$TARGET/.cursor/rules/"
cp "$ROOT_DIR/AGENTS.md" "$TARGET/AGENTS.md"
cp "$ROOT_DIR/CLAUDE.md" "$TARGET/CLAUDE.md"

echo "Installed AdGhost Lily into: $TARGET"
