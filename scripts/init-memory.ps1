<#
.SYNOPSIS
  Cross-platform (Windows/PowerShell) bootstrap for AdGhost Lily working memory.
  Parity with scripts/setup-project.sh init_memory(); safe to re-run (never overwrites).
.EXAMPLE
  pwsh scripts/init-memory.ps1
  pwsh scripts/init-memory.ps1 -ProjectName "My App"
#>
param(
  [string]$ProjectName = "",
  [string]$Root = "."
)

$ErrorActionPreference = "Stop"
$mem = Join-Path $Root ".memory"
New-Item -ItemType Directory -Force -Path $mem | Out-Null

function New-MemFile([string]$name, [string]$content) {
  $path = Join-Path $mem $name
  if (-not (Test-Path $path)) { $content | Set-Content -Path $path -Encoding UTF8 }
}

New-MemFile "file-registry.json" '{"version":"2.3","last_updated":"","session_id":"","files":{},"pending_changes":[],"deleted_files":[]}'
New-MemFile "change-log.json" '{"changes":[]}'
New-MemFile "shadow-index.json" '{"shadow_index":{}}'
New-MemFile "current-stage.json" '{"project_name":"","current_stage":1,"current_stage_name":"idea-validation","stage_status":"not_started","stages_completed":[],"stages_pending":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20],"last_updated":"","deliverables":{}}'
New-MemFile "hot-memory.json" '{"current_stage":1,"current_task":"Project initialization","active_files":[],"recent_decisions":[],"blockers":[],"last_updated":""}'
New-MemFile "session-handoff.json" '{"session_id":"initial","ended_at":"","current_stage":1,"active_task":"Project initialization","files_in_progress":[],"recent_changes":[],"warnings":[],"next_session_recommendations":["Read .memory/hot-memory.md first","Use scoped references only","Update memory after important changes"]}'

$pname = if ($ProjectName) { $ProjectName } else { "[PROJECT_NAME]" }
New-MemFile "hot-memory.md" @"
# Working Memory: $pname

> Primary AI memory. Read this FIRST every session. Append after every task. No secrets.

## Current State
- Stage: 1 - idea-validation
- Active task: Project initialization
- Last session: -

## Tech Stack
- Frontend / Backend / Database / Auth / Hosting: [TO BE DEFINED]

## Key Commands
- Install / Dev / Test / Typecheck / Build: [TO BE DEFINED]

## Decisions (most recent first)
- -

## Known Bugs / Risky Files
- -

## Next 3 Tasks
1. -
2. -
3. -
"@

if (-not (Test-Path (Join-Path $Root ".gitignore"))) { "" | Set-Content -Path (Join-Path $Root ".gitignore") -Encoding UTF8 }
$gi = Join-Path $Root ".gitignore"
$giText = Get-Content $gi -Raw -ErrorAction SilentlyContinue
if ($giText -notmatch '\.memory/session-handoff\.json') {
  Add-Content -Path $gi -Value "`n# AI session memory local runtime`n.memory/session-handoff.json`n.memory/hot-memory.json`n.memory/session-journal.md`n"
}

Write-Host "AdGhost Lily memory initialized at $mem"
Write-Host "Next: read .memory/hot-memory.md, then run /lily audit repo or /lily next."
