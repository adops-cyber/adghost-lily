param(
  [string]$Target = "."
)

$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)

New-Item -ItemType Directory -Force -Path "$Target/skills" | Out-Null
New-Item -ItemType Directory -Force -Path "$Target/.claude/skills" | Out-Null
New-Item -ItemType Directory -Force -Path "$Target/.cursor/skills" | Out-Null
New-Item -ItemType Directory -Force -Path "$Target/.cursor/rules" | Out-Null
New-Item -ItemType Directory -Force -Path "$Target/.codex/skills" | Out-Null

# Canonical skill (source of truth) plus per-editor mirrors
Copy-Item -Recurse -Force "$Root/skills/adghost-lily" "$Target/skills/"
Copy-Item -Recurse -Force "$Root/skills/adghost-lily" "$Target/.claude/skills/"
Copy-Item -Recurse -Force "$Root/skills/adghost-lily" "$Target/.cursor/skills/"
Copy-Item -Recurse -Force "$Root/skills/adghost-lily" "$Target/.codex/skills/"
Copy-Item -Force "$Root/.cursor/rules/adghost-lily.mdc" "$Target/.cursor/rules/"
Copy-Item -Force "$Root/AGENTS.md" "$Target/AGENTS.md"
Copy-Item -Force "$Root/CLAUDE.md" "$Target/CLAUDE.md"

# Version metadata (doctor checks heading <-> VERSION consistency)
if (Test-Path "$Root/VERSION")   { Copy-Item -Force "$Root/VERSION"   "$Target/VERSION" }
if (Test-Path "$Root/README.md") { Copy-Item -Force "$Root/README.md" "$Target/README.md" }

# --- Operational files (required by SKILL.md) ---

# Scripts — the toolchain SKILL.md calls (verify, security-gate, journal, etc.)
if (Test-Path "$Root/scripts") {
  Copy-Item -Recurse -Force "$Root/scripts" "$Target/scripts"
}

# References — stage-router docs loaded by SKILL.md on --deep
if (Test-Path "$Root/references") {
  Copy-Item -Recurse -Force "$Root/references" "$Target/references"
}

# Templates — response scorecards, memory templates, agent registry
if (Test-Path "$Root/templates") {
  Copy-Item -Recurse -Force "$Root/templates" "$Target/templates"
}

# Memory — init only if missing (don't overwrite existing project memory)
if (-not (Test-Path "$Target/.memory/hot-memory.md")) {
  New-Item -ItemType Directory -Force -Path "$Target/.memory" | Out-Null
  $memoryTemplate = "$Root/templates/memory/CLAUDE_MEMORY.md"
  if (Test-Path $memoryTemplate) {
    Copy-Item -Force $memoryTemplate "$Target/.memory/hot-memory.md"
  }
}

# Multi-editor agent configs
if (Test-Path "$Root/ANTIGRAVITY.md") {
  Copy-Item -Force "$Root/ANTIGRAVITY.md" "$Target/ANTIGRAVITY.md"
}
if (Test-Path "$Root/GEMINI.md") {
  Copy-Item -Force "$Root/GEMINI.md" "$Target/GEMINI.md"
}

# Wire IDE hooks (lily-journal auto-logging)
$setupHooks = "$Target/scripts/setup-hooks.py"
if (Test-Path $setupHooks) {
  try { python $setupHooks 2>$null } catch {}
}

Write-Host "Installed AdGhost Lily into: $Target"
Write-Host "  Skills:     .claude/skills, .cursor/skills, .codex/skills"
Write-Host "  Scripts:    scripts/ ($(( Get-ChildItem "$Target/scripts" -File -ErrorAction SilentlyContinue | Measure-Object).Count) files)"
Write-Host "  References: references/"
Write-Host "  Templates:  templates/"
Write-Host "  Memory:     .memory/hot-memory.md"
Write-Host ""
Write-Host "Run '/lily doctor' to verify the installation."
