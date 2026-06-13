#!/usr/bin/env python3
"""Spec -> Task gate. Blocks implementation until spec, plan, and tasks
artifacts exist for a feature. This is the structural anti-hallucination gate.

Usage:
    python3 scripts/check-spec-gate.py                 # report available specs
    python3 scripts/check-spec-gate.py <feature>       # report gate phase (info)
    python3 scripts/check-spec-gate.py <feature> --enforce  # exit non-zero if not ready

Artifacts (either location):
    specs/<feature>/{spec,plan,tasks}.md
    .lily/specs/<feature>/{spec,plan,tasks}.md
"""
from pathlib import Path
import argparse
import sys

ROOT = Path(__file__).resolve().parents[1]
SPEC_DIRS = ["specs", ".lily/specs"]


def feature_dir(feature):
    for base in SPEC_DIRS:
        d = ROOT / base / feature
        if d.is_dir():
            return d
    return None


def has_open_task(tasks_path):
    if not tasks_path.is_file():
        return False
    text = tasks_path.read_text(encoding="utf-8")
    return ("- [ ]" in text) or ("- [x]" in text) or ("- [X]" in text)


def list_specs():
    found = []
    for base in SPEC_DIRS:
        d = ROOT / base
        if d.is_dir():
            for sub in sorted(d.iterdir()):
                if sub.is_dir():
                    found.append(f"{base}/{sub.name}")
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("feature", nargs="?")
    ap.add_argument("--enforce", action="store_true")
    args = ap.parse_args()

    if not args.feature:
        specs = list_specs()
        if specs:
            print("Spec gate: available features")
            for s in specs:
                print(f"  - {s}")
        else:
            print("Spec gate: no specs/ directory in use yet.")
            print("Create specs/<feature>/{spec,plan,tasks}.md to use the gate.")
        sys.exit(0)

    d = feature_dir(args.feature)
    if d is None:
        print(f"Gate: BLOCKED")
        print(f"Phase reached: none")
        print(f"Missing: specs/{args.feature}/spec.md, plan.md, tasks.md")
        print(f"Next action: run /lily prp {args.feature} to draft spec + plan")
        sys.exit(1 if args.enforce else 0)

    spec = (d / "spec.md").is_file()
    plan = (d / "plan.md").is_file()
    tasks = has_open_task(d / "tasks.md")

    if spec and plan and tasks:
        phase = "ready-to-implement"
    elif spec and plan:
        phase = "tasks"
    elif spec:
        phase = "plan"
    else:
        phase = "spec"

    missing = []
    if not spec:
        missing.append("spec.md")
    if not plan:
        missing.append("plan.md")
    if not tasks:
        missing.append("tasks.md (with at least one - [ ] item)")

    ready = spec and plan and tasks
    print(f"Gate: {'PASS' if ready else 'BLOCKED'}")
    print(f"Phase reached: {phase}")
    print(f"Missing: {', '.join(missing) if missing else 'none'}")
    if ready:
        print("Next action: implement one task at a time, verify each (scripts/verify-changes.py)")
    else:
        print(f"Next action: complete {missing[0]} before writing code")

    if args.enforce and not ready:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
