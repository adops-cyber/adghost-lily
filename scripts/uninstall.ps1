<#
.SYNOPSIS
  Uninstall adghost-lily (Lily) from a project it was installed into.

.DESCRIPTION
  Reverses scripts/install.ps1 + scripts/setup-hooks.py: removes Lily-owned files
  and the hooks they wired. DRY-RUN by default - it prints what it WOULD do and
  changes nothing. Re-run with -Force to actually delete.

  Safety guards ("skip files I didn't create"):
   * Refuses to run inside the Lily SOURCE package (detected via bin/install.mjs,
     which a real install never receives) - so it can never delete the package itself.
   * .claude/settings.json: strips ONLY the "hooks" key; every other setting you
     added (model, theme, permissions, ...) is preserved.
   * Root agent docs (CLAUDE.md, AGENTS.md, GEMINI.md, ANTIGRAVITY.md, .windsurfrules)
     are removed ONLY if they still carry Lily's signature. A file you replaced with
     your own content is skipped and reported.
   * VERSION is ambiguous (projects often have their own) - always skipped with a note.
   * Shared dirs (scripts, references, templates, prompts) are Lily-owned but may hold
     files you added. They are shown in the dry-run so you can confirm before -Force.

.PARAMETER Target
  Project root to clean. Defaults to the current directory.

.PARAMETER Force
  Actually perform the deletions/edits. Without it, the script only previews.

.EXAMPLE
  powershell -File scripts/uninstall.ps1            # preview (safe)
  powershell -File scripts/uninstall.ps1 -Force     # remove
#>
[CmdletBinding()]
param(
  [string]$Target = ".",
  [switch]$Force
)

$ErrorActionPreference = "Stop"
$Target = (Resolve-Path -LiteralPath $Target).Path

function Get-TargetPath([string]$rel) { Join-Path $Target $rel }

# --- Hard guard: never "uninstall" the source package itself ---
if (Test-Path -LiteralPath (Get-TargetPath "bin/install.mjs")) {
  Write-Host "REFUSING: '$Target' is the Lily SOURCE package (bin/install.mjs present)," -ForegroundColor Red
  Write-Host "not a project Lily was installed into. Run this from your project root." -ForegroundColor Red
  exit 1
}

if ($Force) { $mode = "REMOVE" } else { $mode = "DRY-RUN (nothing deleted; re-run with -Force)" }
Write-Host "Lily uninstall - $mode"
Write-Host "Target: $Target"
Write-Host ""

$script:planned = 0
$script:skipped = 0

function Remove-LilyPath([string]$rel, [string]$why) {
  $p = Get-TargetPath $rel
  if (-not (Test-Path -LiteralPath $p)) { return }
  if ($Force) {
    Remove-Item -LiteralPath $p -Recurse -Force
    Write-Host "  removed       $rel  ($why)"
  } else {
    Write-Host "  would remove  $rel  ($why)"
  }
  $script:planned++
}

# 1) Namespaced Lily assets - cannot collide with your files, removed unconditionally
$namespaced = @(
  "skills/adghost-lily",
  ".claude/skills/adghost-lily",
  ".cursor/skills/adghost-lily",
  ".codex/skills/adghost-lily",
  ".cursor/rules/adghost-lily.mdc",
  ".memory/hot-memory.md"
)
foreach ($r in $namespaced) { Remove-LilyPath $r "Lily-owned" }

# 2) Lily-owned hook config files (whole-file Lily artifacts)
foreach ($r in @(".cursor/hooks.json", ".agents/hooks.json")) { Remove-LilyPath $r "Lily hook config" }

# 3) Root agent docs - signature-checked so a user-replaced file is left alone
$docSig = "Clean Software Build Agent|Agent Manager Safety Profile|Use AGENTS.md as the main router|adghost-lily|Lily Output Law"
foreach ($r in @("AGENTS.md", "CLAUDE.md", "GEMINI.md", "ANTIGRAVITY.md", ".windsurfrules")) {
  $p = Get-TargetPath $r
  if (-not (Test-Path -LiteralPath $p)) { continue }
  $txt = Get-Content -LiteralPath $p -Raw
  if ($txt -match $docSig) {
    Remove-LilyPath $r "Lily doc (signature matched)"
  } else {
    Write-Host "  SKIP          $r  (no Lily signature; looks user-owned)" -ForegroundColor Yellow
    $script:skipped++
  }
}

# VERSION is too generic to attribute - never auto-delete
if (Test-Path -LiteralPath (Get-TargetPath "VERSION")) {
  Write-Host "  SKIP          VERSION  (ambiguous; delete manually if it is Lily's)" -ForegroundColor Yellow
  $script:skipped++
}

# 4) Shared dirs - Lily-owned, but may contain files you added
foreach ($r in @("scripts", "references", "templates", "prompts")) {
  Remove-LilyPath $r "shared dir - WARNING: also removes any files you added inside"
}

# 5a) Git pre-commit hook - only if it is Lily's (carries the marker)
$gh = Get-TargetPath ".git/hooks/pre-commit"
if (Test-Path -LiteralPath $gh) {
  if ((Get-Content -LiteralPath $gh -Raw) -match "Lily security pre-commit") {
    Remove-LilyPath ".git/hooks/pre-commit" "Lily git hook"
  } else {
    Write-Host "  SKIP          .git/hooks/pre-commit  (not a Lily hook)" -ForegroundColor Yellow
    $script:skipped++
  }
}

# 5b) .claude/settings.json - strip ONLY the "hooks" key, preserve the rest
$cs = Get-TargetPath ".claude/settings.json"
if (Test-Path -LiteralPath $cs) {
  try {
    $json = Get-Content -LiteralPath $cs -Raw | ConvertFrom-Json
    if ($json.PSObject.Properties.Name -contains "hooks") {
      if ($Force) {
        $json.PSObject.Properties.Remove("hooks")
        $out = $json | ConvertTo-Json -Depth 100
        [System.IO.File]::WriteAllText($cs, $out)
        Write-Host "  edited        .claude/settings.json  (removed Lily 'hooks'; kept your other settings)"
      } else {
        Write-Host "  would edit    .claude/settings.json  (remove 'hooks' key, keep other settings)"
      }
      $script:planned++
    }
  } catch {
    Write-Host "  WARN          .claude/settings.json is not valid JSON; left untouched. Remove the 'hooks' block by hand." -ForegroundColor Yellow
  }
}

Write-Host ""
if ($Force) {
  Write-Host "Done. $($script:planned) item(s) removed/edited, $($script:skipped) skipped." -ForegroundColor Green
  Write-Host "Restart your AI IDE so it stops loading the skill."
} else {
  Write-Host "Dry-run: $($script:planned) item(s) would be removed/edited, $($script:skipped) skipped."
  Write-Host "Apply with:  powershell -File scripts/uninstall.ps1 -Force"
}
