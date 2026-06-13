#!/usr/bin/env python3
import json
from pathlib import Path
import sys

REQUIRED_TEMPLATES = [
    "templates/memory/CLAUDE_MEMORY.md",
    "templates/memory/memory-config.json",
    "templates/memory/project-memory-template.json",
    "templates/memory/architecture-memory-template.json",
    "templates/memory/patterns-memory-template.json",
    "templates/memory/bugs-memory-template.json",
    "templates/memory/session-memory-template.json",
]

SECRET_MARKERS = ["sk-", "ghp_", "AKIA", "-----BEGIN", "Bearer ", "DATABASE_URL="]

def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    missing = [p for p in REQUIRED_TEMPLATES if not (root / p).exists()]
    if missing:
        print("Missing memory templates:")
        for p in missing:
            print(f"- {p}")
        return 1

    for path in (root / "templates/memory").glob("*.json"):
        json.loads(path.read_text())

    for path in list((root / "templates/memory").glob("*")) + list((root / "references").glob("6*-*.md")):
        text = path.read_text(errors="ignore")
        for marker in SECRET_MARKERS:
            if marker in text:
                print(f"Potential secret marker in {path}: {marker}")
                return 1

    print("Memory system check passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
