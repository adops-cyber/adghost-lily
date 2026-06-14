#!/usr/bin/env python3
"""Find dead internal path references in Lily skill assets.

Scans skills/adghost-lily/SKILL.md and references/**/*.md for paths under:
references/, scripts/, templates/, prompts/, docs/, checks/

Excludes user-project output targets (docs/PRD.md, etc.) and glob patterns.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SCAN_ROOTS = [
    ROOT / "skills" / "adghost-lily" / "SKILL.md",
]
SCAN_GLOBS = ["references/**/*.md"]

PREFIXES = ("references/", "scripts/", "templates/", "prompts/", "docs/", "checks/")

# User-generated project outputs — not skill-pack assets.
EXCLUDE_EXACT = {
    "docs/PRD.md",
    "docs/TRD.md",
    "docs/API.md",
    "docs/API_SPEC.yaml",
    "docs/SCHEMA.sql",
    "docs/SECURITY.md",
    "docs/OPERATIONS.md",
    "docs/CHANGELOG.md",
    "tests/ui.spec.ts",
    "tests/build",
    "monitoring/docker-compose.yml",
    ".skill/stage-router.md",
}

PATH_RE = re.compile(
    r"(?<![A-Za-z0-9_./-])("
    + "|".join(re.escape(p) for p in PREFIXES)
    + r"(?:(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_.-]+)\.[A-Za-z0-9]+)"
)


def is_valid_link(path: str) -> bool:
    if not path or path.endswith("/"):
        return False
    base = path.rsplit("/", 1)[-1]
    return "." in base and len(base) >= 4 and not base.startswith(".")


def normalize(path: str) -> str:
    return path.replace("\\", "/").lstrip("./")


def is_excluded(path: str) -> bool:
    if path in EXCLUDE_EXACT:
        return True
    if "*" in path or "{" in path:
        return True
    return False


def collect_files() -> list[Path]:
    files: list[Path] = []
    for p in SCAN_ROOTS:
        if p.is_file():
            files.append(p)
    for pattern in SCAN_GLOBS:
        files.extend(sorted(ROOT.glob(pattern)))
    return files


def find_dead() -> list[tuple[str, str, str]]:
    dead: list[tuple[str, str, str]] = []
    seen: set[tuple[str, str]] = set()
    for src in collect_files():
        text = src.read_text(encoding="utf-8", errors="replace")
        rel_src = src.relative_to(ROOT).as_posix()
        for m in PATH_RE.finditer(text):
            raw = normalize(m.group(1))
            if not is_valid_link(raw):
                continue
            if is_excluded(raw):
                continue
            key = (rel_src, raw)
            if key in seen:
                continue
            seen.add(key)
            if not (ROOT / raw).is_file():
                dead.append((rel_src, raw, m.group(0)))
    return dead


def main() -> int:
    dead = find_dead()
    if not dead:
        print("Internal links OK")
        return 0
    print(f"Dead internal links: {len(dead)}")
    for src, path, _ in sorted(dead):
        print(f"  {path}  <-  {src}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
