param(
  [string]$Target = "."
)

$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)

New-Item -ItemType Directory -Force -Path "$Target/.claude/skills" | Out-Null
New-Item -ItemType Directory -Force -Path "$Target/.cursor/skills" | Out-Null
New-Item -ItemType Directory -Force -Path "$Target/.cursor/rules" | Out-Null
New-Item -ItemType Directory -Force -Path "$Target/.codex/skills" | Out-Null

Copy-Item -Recurse -Force "$Root/skills/adghost-lily" "$Target/.claude/skills/"
Copy-Item -Recurse -Force "$Root/skills/adghost-lily" "$Target/.cursor/skills/"
Copy-Item -Recurse -Force "$Root/skills/adghost-lily" "$Target/.codex/skills/"
Copy-Item -Force "$Root/.cursor/rules/adghost-lily.mdc" "$Target/.cursor/rules/"
Copy-Item -Force "$Root/AGENTS.md" "$Target/AGENTS.md"
Copy-Item -Force "$Root/CLAUDE.md" "$Target/CLAUDE.md"

Write-Host "Installed AdGhost Lily into: $Target"
