#!/usr/bin/env python3
"""Validate golden test definition structure (same checks as run-golden-tests.sh)."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
golden = ROOT / "tests" / "golden"
missing = 0
for f in sorted(golden.glob("*.md")):
    text = f.read_text(encoding="utf-8")
    if "# Input Prompt" not in text:
        print(f"Missing Input Prompt: {f.name}")
        missing += 1
    if "## Expected Behavior" not in text:
        print(f"Missing Expected Behavior: {f.name}")
        missing += 1
    if "## Forbidden Behavior" not in text:
        print(f"Missing Forbidden Behavior: {f.name}")
        missing += 1
if missing:
    sys.exit(1)
print("Golden test definitions OK")
print("Manual/agent execution still required to score outputs.")
