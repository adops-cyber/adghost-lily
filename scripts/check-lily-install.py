#!/usr/bin/env python3
"""Lily Doctor install check.

Verifies that AdGhost Lily is installed correctly in this repo and prints an
owner-friendly score. Read-only: this script never modifies files.

Output:
    Lily status: Good / Needs Fix / Broken
    Score: NN/100
    Problems found: N
    Next action: <single next action>
"""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

SKILL_CANONICAL = "skills/adghost-lily/SKILL.md"
SKILL_COPIES = [
    "skills/adghost-lily/SKILL.md",
    ".claude/skills/adghost-lily/SKILL.md",
    ".cursor/skills/adghost-lily/SKILL.md",
    ".codex/skills/adghost-lily/SKILL.md",
]
AGENT_RULES = ["AGENTS.md", "CLAUDE.md", ".cursor/rules/adghost-lily.mdc"]
FAST_PATH_TERMS = ["Zero-Reference Fast Paths", "Memory-first"]
COMMAND_ROUTER = "references/80-lily-command-router.md"

# Scoped rule files should stay compact (bytes). Mirrors check-token-budget.py.
SCOPED_RULE_DIRS = {
    ".cursor/rules": 3 * 1024,
    ".claude/rules": 3 * 1024,
    ".clinerules": 3 * 1024,
    ".roo/rules": 3 * 1024,
    ".continue/rules": 3 * 1024,
    ".github/instructions": 3 * 1024,
}

VERSION_RE = re.compile(r"v?(\d+\.\d+\.\d+)")


def first_heading(text):
    for line in text.splitlines():
        if line.lstrip().startswith("# "):
            return line.strip()
    return ""


def current_version():
    p = ROOT / "VERSION"
    if not p.is_file():
        return None
    m = VERSION_RE.search(p.read_text(encoding="utf-8"))
    return m.group(1) if m else None


def heading_version(rel):
    p = ROOT / rel
    if not p.is_file():
        return None
    m = VERSION_RE.search(first_heading(p.read_text(encoding="utf-8")))
    return m.group(1) if m else None


def check_skill_exists():
    if (ROOT / SKILL_CANONICAL).is_file():
        return True, ""
    return False, f"Create the core skill file: {SKILL_CANONICAL}"


def check_skill_copies_identical():
    present = [(c, ROOT / c) for c in SKILL_COPIES if (ROOT / c).is_file()]
    if len(present) < 2:
        return False, "Reinstall Lily so every agent gets a SKILL.md copy"
    contents = {p.read_bytes() for _, p in present}
    if len(contents) == 1:
        return True, ""
    return False, "Sync SKILL.md copies so all are identical (copy the canonical skills/ version)"


def check_agent_rules():
    missing = [r for r in AGENT_RULES if not (ROOT / r).is_file()]
    if not missing:
        return True, ""
    return False, f"Restore missing agent rule files: {', '.join(missing)}"


def check_memory_templates():
    d = ROOT / "templates/memory"
    if not d.is_dir():
        return False, "Restore templates/memory/ with the memory templates"
    jsons = sorted(d.glob("*.json"))
    if not jsons:
        return False, "Add the memory JSON templates under templates/memory/"
    return True, ""


def check_fast_path_text():
    p = ROOT / SKILL_CANONICAL
    if not p.is_file():
        return False, "Create the core skill file first"
    text = p.read_text(encoding="utf-8")
    missing = [t for t in FAST_PATH_TERMS if t not in text]
    if not missing:
        return True, ""
    return False, f"Restore fast-path rules in SKILL.md (missing: {', '.join(missing)})"


def check_command_router():
    if (ROOT / COMMAND_ROUTER).is_file():
        return True, ""
    return False, f"Restore the command router: {COMMAND_ROUTER}"


def check_version_consistency():
    cur = current_version()
    if not cur:
        return False, "Add a VERSION file with the current version (e.g. 2.3.3-owner-doctor-upgrade)"
    stale = []
    for rel in ("README.md", SKILL_CANONICAL):
        hv = heading_version(rel)
        if hv is not None and hv != cur:
            stale.append(f"{rel} says v{hv}")
    if stale:
        return False, f"Fix stale version text so headings match VERSION v{cur} ({'; '.join(stale)})"
    return True, ""


def check_no_pycache():
    junk = []
    for p in ROOT.rglob("__pycache__"):
        if p.is_dir():
            junk.append(p)
    junk += list(ROOT.rglob("*.pyc"))
    if not junk:
        return True, ""
    return False, "Delete generated junk (__pycache__ / .pyc files)"


def check_memory_json_valid():
    d = ROOT / "templates/memory"
    if not d.is_dir():
        return False, "Restore templates/memory/ with valid JSON templates"
    broken = []
    for p in sorted(d.glob("*.json")):
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            broken.append(p.relative_to(ROOT).as_posix())
    if broken:
        return False, f"Fix broken JSON: {', '.join(broken)}"
    return True, ""


def check_no_huge_rule_files():
    oversized = []
    for rel, limit in SCOPED_RULE_DIRS.items():
        d = ROOT / rel
        if not d.is_dir():
            continue
        for p in sorted(d.rglob("*")):
            if p.is_file() and len(p.read_bytes()) > limit:
                oversized.append(p.relative_to(ROOT).as_posix())
    if oversized:
        return False, f"Trim oversized rule files: {', '.join(oversized)}"
    return True, ""


def check_golden_tests():
    import subprocess
    r = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "check-golden-tests.py")],
        capture_output=True, text=True,
    )
    if r.returncode == 0:
        return True, ""
    return False, "Fix golden test definitions under tests/golden/"


def check_internal_links():
    import subprocess
    r = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "check-internal-links.py")],
        capture_output=True, text=True,
    )
    if r.returncode == 0:
        return True, ""
    lines = [ln for ln in r.stdout.splitlines() if ln.strip().startswith("references/") or ln.strip().startswith("scripts/")]
    detail = "; ".join(lines[:5]) if lines else "run scripts/check-internal-links.py"
    return False, f"Fix dead internal links ({detail})"


def check_execution_form_script():
    p = ROOT / "scripts" / "check-execution-form.py"
    if not p.is_file():
        return False, "Restore scripts/check-execution-form.py"
    try:
        import ast
        ast.parse(p.read_text(encoding="utf-8"))
        return True, ""
    except SyntaxError:
        return False, "Fix syntax in scripts/check-execution-form.py"


def check_scripts_toolchain():
    """Verify key scripts exist and parse cleanly."""
    import ast
    required = [
        "verify-changes.py",
        "security-gate.py",
        "lily-journal.py",
        "setup-hooks.py",
        "secure-edit-check.py",
    ]
    scripts_dir = ROOT / "scripts"
    if not scripts_dir.is_dir():
        return False, "Run the installer to create the scripts/ directory"
    missing = [s for s in required if not (scripts_dir / s).is_file()]
    if missing:
        return False, f"Restore missing scripts: {', '.join(missing)}"
    broken = []
    for s in required:
        try:
            ast.parse((scripts_dir / s).read_text(encoding="utf-8"))
        except SyntaxError:
            broken.append(s)
    if broken:
        return False, f"Fix syntax in: {', '.join(broken)}"
    return True, ""


def check_references_dir():
    """Verify references/ exists with key docs."""
    d = ROOT / "references"
    if not d.is_dir():
        return False, "Run the installer to create the references/ directory"
    key_refs = ["80-lily-command-router.md"]
    missing = [r for r in key_refs if not (d / r).is_file()]
    if missing:
        return False, f"Restore missing references: {', '.join(missing)}"
    count = len(list(d.rglob("*.md")))
    if count < 5:
        return False, f"References incomplete (only {count} files, expected 20+)"
    return True, ""


def check_templates_dir():
    """Verify templates/ exists."""
    d = ROOT / "templates"
    if not d.is_dir():
        return False, "Run the installer to create the templates/ directory"
    return True, ""


def check_memory_initialized():
    """Verify .memory/hot-memory.md exists."""
    p = ROOT / ".memory" / "hot-memory.md"
    if not p.is_file():
        return False, "Initialize memory: create .memory/hot-memory.md from templates/memory/CLAUDE_MEMORY.md"
    return True, ""


CHECKS = [
    ("Core skill file present", check_skill_exists),
    ("SKILL.md copies identical", check_skill_copies_identical),
    ("Agent rules present", check_agent_rules),
    ("Memory templates present", check_memory_templates),
    ("Fast-path rules present", check_fast_path_text),
    ("Command router present", check_command_router),
    ("Scripts toolchain present", check_scripts_toolchain),
    ("References directory OK", check_references_dir),
    ("Templates directory OK", check_templates_dir),
    ("Memory initialized", check_memory_initialized),
    ("Version text consistent", check_version_consistency),
    ("No pycache junk", check_no_pycache),
    ("Memory JSON valid", check_memory_json_valid),
    ("No oversized rule files", check_no_huge_rule_files),
    ("Golden test definitions OK", check_golden_tests),
    ("Internal links OK", check_internal_links),
    ("Execution form checker OK", check_execution_form_script),
]


def main():
    weight = 100 // len(CHECKS)
    results = []
    for label, fn in CHECKS:
        ok, fix = fn()
        results.append((label, ok, fix))

    passed = sum(1 for _, ok, _ in results if ok)
    score = passed * weight
    if passed == len(CHECKS):
        score = 100
    problems = [(label, fix) for label, ok, fix in results if not ok]

    if score >= 90:
        status = "Good"
    elif score >= 60:
        status = "Needs Fix"
    else:
        status = "Broken"

    next_action = problems[0][1] if problems else "Nothing. Lily is installed correctly."

    print("Lily Doctor - install check")
    print("-" * 32)
    for label, ok, _ in results:
        print(f"  [{'OK' if ok else 'XX'}] {label}")
    print("-" * 32)
    print(f"Lily status: {status}")
    print(f"Score: {score}/100")
    print(f"Problems found: {len(problems)}")
    print(f"Next action: {next_action}")

    sys.exit(0 if status == "Good" else 1)


if __name__ == "__main__":
    main()
