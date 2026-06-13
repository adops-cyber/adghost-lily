#!/usr/bin/env bash
set -euo pipefail
PROJECT_NAME="${1:-}"; STACK="${2:-generic}"
init_memory(){
  mkdir -p .memory
  [ -f .memory/file-registry.json ] || printf '%s\n' '{"version":"2.3","last_updated":"","session_id":"","files":{},"pending_changes":[],"deleted_files":[]}' > .memory/file-registry.json
  [ -f .memory/change-log.json ] || printf '%s\n' '{"changes":[]}' > .memory/change-log.json
  [ -f .memory/shadow-index.json ] || printf '%s\n' '{"shadow_index":{}}' > .memory/shadow-index.json
  [ -f .memory/current-stage.json ] || printf '%s\n' '{"project_name":"","current_stage":1,"current_stage_name":"idea-validation","stage_status":"not_started","stages_completed":[],"stages_pending":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20],"last_updated":"","deliverables":{}}' > .memory/current-stage.json
  [ -f .memory/hot-memory.json ] || printf '%s\n' '{"current_stage":1,"current_task":"Project initialization","active_files":[],"recent_decisions":[],"blockers":[],"last_updated":""}' > .memory/hot-memory.json
  [ -f .memory/session-handoff.json ] || printf '%s\n' '{"session_id":"initial","ended_at":"","current_stage":1,"active_task":"Project initialization","files_in_progress":[],"recent_changes":[],"warnings":[],"next_session_recommendations":["Run ./scripts/ai-session-startup.sh","Use scoped references only","Update file registry after important changes"]}' > .memory/session-handoff.json
}
update_gitignore(){
  [ -f .gitignore ] || touch .gitignore
  grep -q '^node_modules/' .gitignore || printf '\nnode_modules/\n__pycache__/\n*.pyc\n.env.local\n.env.*.local\nbuild/\ndist/\n.next/\n.DS_Store\n' >> .gitignore
  grep -q '^\.memory/session-handoff.json' .gitignore || printf '\n# AI session memory local runtime\n.memory/session-handoff.json\n.memory/hot-memory.json\n' >> .gitignore
}
if [ -n "$PROJECT_NAME" ]; then
  [ ! -e "$PROJECT_NAME" ] || { echo "ERROR: target exists: $PROJECT_NAME" >&2; exit 1; }
  mkdir -p "$PROJECT_NAME"
  cp -R references templates prompts scripts docs checks tests examples AGENTS.md CLAUDE.md CONVENTIONS.md README.md SECURITY.md VERSION "$PROJECT_NAME" 2>/dev/null || true
  mkdir -p "$PROJECT_NAME/.cursor" "$PROJECT_NAME/.claude" "$PROJECT_NAME/.github" "$PROJECT_NAME/.hooks"
  cp -R .cursor/rules "$PROJECT_NAME/.cursor/" 2>/dev/null || true
  cp -R .claude/rules "$PROJECT_NAME/.claude/" 2>/dev/null || true
  cp -R .github/instructions "$PROJECT_NAME/.github/" 2>/dev/null || true
  cp -R .hooks "$PROJECT_NAME/.hooks" 2>/dev/null || true
  cd "$PROJECT_NAME"
fi
init_memory; update_gitignore
echo "AdGhost Lily initialized. Stack: $STACK"
echo "Next: ./scripts/ai-session-startup.sh, then start Stage 1."
echo "Start with /lily audit repo for existing repos."
