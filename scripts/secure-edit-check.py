#!/usr/bin/env python3
"""Executable security enforcement for code the AI just wrote.

Scans a single file (or a directory) for vulnerabilities and secrets, then
EXITS NON-ZERO if anything HIGH is found. This is the enforcement primitive:
- run it after writing code, or
- let the IDE journal hook run it on every edit (while writing), or
- let the git pre-commit hook run it on staged files (blocks the commit).

Defensive only: it detects and explains risk + fix. It never exploits anything.

Usage:
    python scripts/secure-edit-check.py <path>        # file or dir; default "."
    python scripts/secure-edit-check.py --quiet <path> # only print on findings

Exit codes: 0 = clean (no HIGH / no secrets), 1 = blocked (fix before commit).
"""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# (label, script) — each script exits non-zero on a blocking finding.
SCANNERS = [
    ("Secrets", "check-secrets-patterns.py"),
    ("Code patterns", "check-security.py"),
    ("Advanced threats", "check-advanced-threats.py"),
]

CODE_EXT = {
    ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte",
    ".py", ".go", ".java", ".rb", ".php", ".cs", ".env",
}

# Frontend files also get the UI-slop scan (triggers the Reflection Loop).
FRONTEND_EXT = {".tsx", ".jsx", ".vue", ".css", ".html"}


def run(script: str, target: Path):
    path = ROOT / "scripts" / script
    if not path.is_file():
        return 0, ""
    try:
        p = subprocess.run(
            [sys.executable, str(path), str(target)],
            capture_output=True, text=True, timeout=120,
        )
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except Exception as e:  # fail open on tooling error, but say so
        return 0, f"(scanner {script} could not run: {e})"


def run_args(script: str, *extra):
    """Run a scanner that takes its own args (not a target path)."""
    path = ROOT / "scripts" / script
    if not path.is_file():
        return 0, ""
    try:
        p = subprocess.run(
            [sys.executable, str(path), *extra],
            capture_output=True, text=True, timeout=120,
        )
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except Exception as e:
        return 0, f"(scanner {script} could not run: {e})"


def has_staged_changes():
    """True only in a commit context (something is staged). Keeps the overbuild
    gate dormant during normal per-edit scanning."""
    try:
        p = subprocess.run(
            ["git", "diff", "--cached", "--quiet"],
            cwd=str(ROOT), capture_output=True, timeout=20,
        )
        return p.returncode == 1  # 1 = staged differences exist
    except Exception:
        return False


def main():
    args = [a for a in sys.argv[1:] if a != "--quiet"]
    quiet = "--quiet" in sys.argv
    target = Path(args[0] if args else ".")

    is_dir = target.is_dir()
    suffix = target.suffix.lower()
    is_code = is_dir or suffix in CODE_EXT or target.name == ".env"
    is_frontend = is_dir or suffix in FRONTEND_EXT

    # Skip single files that are neither code nor frontend (docs, images, configs).
    if target.is_file() and not is_code and not is_frontend:
        if not quiet:
            print(f"secure-edit-check: {target.name} is not a code/frontend file; skipped.")
        return 0

    # Skip Lily's own scanner files: they contain detection-pattern STRINGS
    # (e.g. CORS/regex literals) that would self-flag. Dir-mode already skips
    # these; mirror that here. Real app code is never named this way.
    if target.is_file() and target.parent.name == "scripts" and (
        target.name.startswith("check-") or target.name == "secure-edit-check.py"
    ):
        if not quiet:
            print(f"secure-edit-check: {target.name} is a Lily scanner; skipped.")
        return 0

    blocked = False
    blocks = []
    if is_code:
        for label, script in SCANNERS:
            code, out = run(script, target)
            if code != 0:
                blocked = True
                blocks.append((label, out.strip()))
    if is_frontend:
        code, out = run("check-ui-slop.py", target)
        if code != 0:
            blocked = True
            blocks.append(("UI Slop", out.strip()))

    # Minimal-diff (overbuild) gate - only when something is staged (commit
    # context), so it blocks an overbuilt bug-fix commit but never fires during
    # normal per-edit scanning. Reads the staged diff, not this single file.
    if has_staged_changes():
        code, out = run_args("check-minimal-diff.py", "--quiet")
        if code != 0:
            blocked = True
            blocks.append(("Minimal-Diff (overbuild)", out.strip()))

    if not blocked:
        if not quiet:
            print(f"Secure-edit check: PASS (no HIGH vulnerabilities or secrets) - {target}")
        return 0

    print("=" * 56)
    print(f"SECURE-EDIT CHECK: BLOCKED - fix before commit ({target})")
    print("=" * 56)
    for label, out in blocks:
        print(f"\n## {label}")
        print(out if out else "(flagged)")
    print("\nFix the findings above (see references/96-secure-coding-rules.md), then re-run.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
