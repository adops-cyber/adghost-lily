#!/usr/bin/env python3
"""Token behavior audit guard.

Runtime token use is judged by the AI using references/90-token-behavior-audit.md.
This script only verifies that the token-discipline rules are installed and that
the audit reference exists and is well-formed, then prints the owner-facing
checklist. Read-only.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

SKILL = ROOT / "skills/adghost-lily/SKILL.md"
REFERENCE = ROOT / "references/90-token-behavior-audit.md"

SKILL_TERMS = [
    "Fast-Path First",
    "Memory-first",
    "Token Discipline",
    "Never load the whole pack",
]
REFERENCE_TERMS = [
    "Token behavior: Good / Wasteful",
    "Fast-path used",
    "Memory checked first",
    "References loaded",
    "Answer size",
]

CHECKLIST = """Token behavior checklist (applied by the AI to its own session):
  - Fast-path used before loading any reference?
  - Memory checked first for existing repos?
  - References loaded kept to the minimum (0 for simple tasks)?
  - Avoided deep mode when not needed?
  - Avoided full-file reads when a snippet would do?
  - Answer compact (no long theory)?
Output: Token behavior Good/Wasteful + Fast-path used + Memory checked first
        + References loaded + Answer size."""


def main():
    problems = []

    if not SKILL.is_file():
        problems.append(f"Missing {SKILL.relative_to(ROOT).as_posix()}")
    else:
        text = SKILL.read_text(encoding="utf-8")
        for t in SKILL_TERMS:
            if t not in text:
                problems.append(f"SKILL.md missing token rule: '{t}'")

    if not REFERENCE.is_file():
        problems.append(f"Missing {REFERENCE.relative_to(ROOT).as_posix()}")
    else:
        text = REFERENCE.read_text(encoding="utf-8")
        for t in REFERENCE_TERMS:
            if t not in text:
                problems.append(f"reference 90 missing: '{t}'")

    if problems:
        print("Token behavior rules: NOT installed correctly")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)

    print("Token behavior rules: installed")
    print(CHECKLIST)


if __name__ == "__main__":
    main()
