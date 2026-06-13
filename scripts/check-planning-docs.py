#!/usr/bin/env python3
"""Lightweight planning-document checker for AI-built projects."""
from __future__ import annotations
import sys
from pathlib import Path

REQUIRED_BY_STAGE = {
    'prd': ['problem', 'success metric', 'user stor', 'out of scope', 'risk'],
    'trd': ['architecture', 'adr', 'auth', 'security', 'observability', 'deployment'],
    'api': ['method', 'path', 'auth', 'validation', 'error', 'rate limit'],
    'database': ['table', 'foreign key', 'index', 'constraint', 'migration'],
}

CANDIDATES = {
    'prd': ['PRD.md', 'PRD_FULL.md', 'docs/PRD.md'],
    'trd': ['TRD.md', 'TRD_FULL.md', 'docs/TRD.md'],
    'api': ['API_DESIGN.md', 'API_SPEC.yaml', 'openapi.yaml', 'docs/API.md'],
    'database': ['SCHEMA.sql', 'schema.sql', 'docs/DATABASE.md'],
}

def read_existing(root: Path, names: list[str]) -> str:
    text = []
    for name in names:
        p = root / name
        if p.exists() and p.is_file():
            text.append(p.read_text(errors='ignore'))
    return '\n'.join(text).lower()

def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
    failed = False
    for stage, keywords in REQUIRED_BY_STAGE.items():
        content = read_existing(root, CANDIDATES[stage])
        if not content:
            print(f'[WARN] missing {stage.upper()} document candidate: {CANDIDATES[stage]}')
            continue
        missing = [kw for kw in keywords if kw not in content]
        if missing:
            failed = True
            print(f'[FAIL] {stage.upper()} document missing signals: {", ".join(missing)}')
        else:
            print(f'[OK] {stage.upper()} document has required signals')
    return 1 if failed else 0

if __name__ == '__main__':
    raise SystemExit(main())
