#!/usr/bin/env python3
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
required = [
    'references/80-lily-command-router.md',
    'references/81-execution-contracts.md',
    'references/87-command-permission-policy.md',
    'templates/COMMAND_OUTPUT.md',
    'prompts/lily-command-prompts.md',
]
missing = [p for p in required if not (ROOT / p).is_file()]
if missing:
    print('Missing command contract files:')
    for p in missing:
        print(f'- {p}')
    sys.exit(1)
router = (ROOT / 'references/80-lily-command-router.md').read_text(encoding='utf-8')
needed_terms = ['/lily audit ui', 'read-only', 'execute-prp', 'max_reference_files', 'Token discipline']
failed = [t for t in needed_terms if t not in router]
if failed:
    print('Command router missing terms:')
    for t in failed:
        print(f'- {t}')
    sys.exit(1)
print('Command contracts OK')
