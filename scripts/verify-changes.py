#!/usr/bin/env python3
"""Wired verification: auto-detect the project stack and run the project's own
lint, typecheck, tests, and build. Prints a result table and exits non-zero if
any check that ran failed.

Used by /lily verify, /lily fix-one, and /lily execute-prp so "done" means
"verified", not "claimed". It only invokes the project's own check commands.

Usage:
    python3 scripts/verify-changes.py [--quick] [--dir PATH]
      --quick  lint + typecheck only (fast inner loop)
      --dir    project root to verify (default: current directory)
"""
from pathlib import Path
import argparse
import json
import shutil
import subprocess
import sys

TIMEOUT = 1800


def run(cmd, cwd):
    try:
        p = subprocess.run(
            cmd, cwd=str(cwd), capture_output=True, text=True, timeout=TIMEOUT
        )
        return p.returncode, ((p.stdout or "") + (p.stderr or "")).strip()
    except FileNotFoundError:
        return None, f"command not found: {cmd[0]}"
    except subprocess.TimeoutExpired:
        return 1, "timed out"


def node_pm(root):
    if (root / "pnpm-lock.yaml").exists():
        return "pnpm"
    if (root / "yarn.lock").exists():
        return "yarn"
    if (root / "package-lock.json").exists():
        return "npm"
    if (root / "package.json").exists():
        return "npm"
    return None


def pm_exe(pm):
    return shutil.which(pm)


def collect_node_checks(root, quick):
    """Return list of (label, cmd) for Node scripts that exist."""
    pkg = root / "package.json"
    if not pkg.exists():
        return [], None
    try:
        scripts = json.loads(pkg.read_text(encoding="utf-8")).get("scripts", {})
    except Exception:
        return [], None
    pm = node_pm(root)
    exe = pm_exe(pm) if pm else None
    wanted = ["lint", "typecheck", "type-check"]
    if not quick:
        wanted += ["test", "build"]
    checks = []
    seen_labels = set()
    for name in wanted:
        if name in scripts:
            label = "typecheck" if name in ("typecheck", "type-check") else name
            if label in seen_labels:
                continue
            seen_labels.add(label)
            if exe:
                checks.append((label, [exe, "run", name]))
            else:
                checks.append((label, None))  # pm not installed
    return checks, pm


def is_python_project(root):
    markers = ["pyproject.toml", "setup.cfg", "setup.py", "requirements.txt"]
    return any((root / m).exists() for m in markers)


def collect_python_checks(root, quick):
    checks = []
    ruff = shutil.which("ruff")
    flake8 = shutil.which("flake8")
    mypy = shutil.which("mypy")
    pytest = shutil.which("pytest")
    if ruff:
        checks.append(("lint", [ruff, "check", "."]))
    elif flake8:
        checks.append(("lint", [flake8, "."]))
    else:
        checks.append(("lint", None))
    if mypy:
        checks.append(("typecheck", [mypy, "."]))
    else:
        checks.append(("typecheck", None))
    if not quick:
        if pytest:
            checks.append(("tests", [pytest, "-q"]))
        else:
            checks.append(("tests", None))
    return checks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--dir", default=".")
    args = ap.parse_args()
    root = Path(args.dir).resolve()

    checks = []
    stack = []
    if (root / "package.json").exists():
        node_checks, pm = collect_node_checks(root, args.quick)
        if node_checks:
            stack.append(f"Node ({pm})")
            checks += node_checks
    if is_python_project(root):
        stack.append("Python")
        checks += collect_python_checks(root, args.quick)

    # UI slop gate: scan modified frontend files (no-op if none changed).
    slop = Path(__file__).resolve().parent / "check-ui-slop.py"
    if slop.is_file():
        stack.append("Frontend (ui-slop)")
        checks.append(("ui-slop", [sys.executable, str(slop), "--quiet"]))

    # Minimal-diff gate (Ponytail): block overbuilt bug fixes. No-op unless the
    # current diff is a classified bug fix that overbuilds (see check-minimal-diff.py).
    mindiff = Path(__file__).resolve().parent / "check-minimal-diff.py"
    if mindiff.is_file():
        stack.append("Minimal-diff")
        checks.append(("minimal-diff", [sys.executable, str(mindiff), "--quiet"]))

    print(f"Verify changes in: {root}")
    if not checks:
        print("Stack: none detected (no package.json scripts / Python project markers)")
        print("Result: no checks to run -> nothing to verify (pass)")
        print("Status: NOT verified (no checks present)")
        sys.exit(0)

    print(f"Stack: {', '.join(stack)}")
    print("-" * 48)
    failed = False
    ran_any = False
    results = []
    for label, cmd in checks:
        if cmd is None:
            results.append((label, "SKIP", "tool not installed"))
            continue
        code, out = run(cmd, root)
        if code is None:
            results.append((label, "SKIP", out))
        elif code == 0:
            ran_any = True
            results.append((label, "PASS", ""))
        else:
            ran_any = True
            failed = True
            tail = "\n".join(out.splitlines()[-15:]) if out else ""
            results.append((label, "FAIL", tail))

    # Tier 2 UI gate: live Playwright visual check. Boot a browser ONLY when the
    # repo is actually a frontend project (vite/next config) AND Tier 1 (static
    # ui-slop) did not fail - so the heavy browser runs only on already-clean code.
    visual = Path(__file__).resolve().parent / "check-ui-visual.py"
    is_frontend = any(
        (root / f).exists()
        for f in ("vite.config.ts", "vite.config.js", "vite.config.mjs",
                  "next.config.ts", "next.config.js", "next.config.mjs")
    )
    slop_status = next((s for (l, s, _) in results if l == "ui-slop"), None)
    if visual.is_file() and is_frontend and slop_status != "FAIL":
        code, out = run([sys.executable, str(visual), "--quiet"], root)
        low = (out or "").lower()
        if code is None:
            results.append(("ui-visual", "SKIP", out))
        elif code != 0:
            ran_any = True
            failed = True
            tail = "\n".join(out.splitlines()[-15:]) if out else ""
            results.append(("ui-visual", "FAIL", tail))
        elif "skipped" in low:
            results.append(("ui-visual", "SKIP", out.strip()))
        else:
            ran_any = True
            results.append(("ui-visual", "PASS", ""))

    for label, status, note in results:
        print(f"  {status:5} {label}")
    print("-" * 48)
    for label, status, note in results:
        if status == "FAIL" and note:
            print(f"\n[{label}] failure output (last lines):\n{note}\n")

    if failed:
        print("Status: NOT verified (a check failed)")
        sys.exit(1)
    if not ran_any:
        print("Status: NOT verified (tools not installed; checks skipped)")
        sys.exit(0)
    print("Status: Verified")
    sys.exit(0)


if __name__ == "__main__":
    main()
