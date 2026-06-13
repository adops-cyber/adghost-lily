#!/usr/bin/env python3
"""
File Upload Security Checker

Defensive heuristic scanner for risky upload patterns. It is not a full SAST tool.
Use it as a guardrail in pre-commit/CI, then manually review findings.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Iterable

CODE_EXTENSIONS = {'.js', '.jsx', '.ts', '.tsx', '.py', '.go', '.java', '.rb', '.php', '.cs'}
EXCLUDED_DIRS = {
    'node_modules', '.git', 'dist', 'build', 'coverage', '.next', '.nuxt', 'vendor', '__pycache__',
    # Framework/tooling and Lily's own pack files are not the app under review.
    'references', 'templates', 'examples', 'prompts', 'docs', 'checks', 'mcp', 'mcps',
    'agent-transcripts', '.claude', '.cursor', '.codex', '.continue', '.roo', '.clinerules',
    '.ruler', '.hooks', '.github',
}

# The scanner must not scan its own source (its pattern literals are not findings).
SELF_PATH = Path(__file__).resolve()

PATTERNS: dict[str, list[str]] = {
    # Directly saving user-controlled upload objects is dangerous unless a surrounding safe pipeline exists.
    'raw_upload_saved': [
        r"req\.files?\b.*\.(mv|save|path)\b",
        r"move_uploaded_file\s*\(",
        # Require a clear upload signal in the call, not just a path variable named "file".
        r"fs\.(writeFile|writeFileSync|createWriteStream)\s*\([^\n]*(req\.(files?|body)\b|\bupload|multipart|\.buffer\b|multer|formidable)",
        r"Files\.copy\s*\([^\n]*(request|upload|multipart)",
    ],
    # Extension checks are weak when used alone.
    'extension_only_check': [
        r"\.endsWith\s*\(\s*[\"']\.",
        r"\.includes\s*\(\s*[\"']\.",
        r"\.indexOf\s*\(\s*[\"']\.",
        r"path\.extname\s*\([^)]*\)",
        r"originalname\b.*\.(split|match|endsWith|includes)",
    ],
    # Uploads inside public/static/www paths are commonly served directly.
    'possible_webroot_upload_storage': [
        r"[\"'](?:public|static|www|htdocs)/[^\"']*(?:upload|file|media)",
        r"[\"'](?:uploads|files|media)/public[^\"']*[\"']",
    ],
    # Risky parsers/configurations that need tight limits and validation.
    'dangerous_upload_config': [
        r"keepExtensions\s*:\s*true",
        r"preserveExtension\s*:\s*true",
        r"multer\s*\(\s*\{\s*\}\s*\)",
        r"formidable\s*\(\s*\{\s*\}\s*\)",
    ],
    # File type validation based only on client-supplied metadata is weak.
    'client_mime_trust': [
        r"\b(mimetype|contentType|content-type)\b.*\b(startsWith|includes|match|===|==)\b",
        r"\b(file\.type|req\.file\.mimetype|req\.files\[[^\]]+\]\.mimetype)\b",
    ],
    # TODO/FIXME markers related to upload validation.
    'upload_validation_todo': [
        r"TODO.*(mime|upload|file type|size limit|virus|scan)",
        r"FIXME.*(mime|upload|file type|size limit|virus|scan)",
    ],
}

SEVERITY = {
    'raw_upload_saved': 'HIGH',
    'possible_webroot_upload_storage': 'HIGH',
    'dangerous_upload_config': 'HIGH',
    'extension_only_check': 'MEDIUM',
    'client_mime_trust': 'MEDIUM',
    'upload_validation_todo': 'LOW',
}

SAFE_HINTS = [
    re.compile(r"magic\s*(bytes|number)?", re.I),
    re.compile(r"file-type", re.I),
    re.compile(r"clamav|virus|malware", re.I),
    re.compile(r"sharp\s*\(|imagemagick|pillow", re.I),
    re.compile(r"limits\s*:\s*\{|fileSize|maxFileSize|max_size", re.I),
    re.compile(r"randomUUID|uuid|crypto\.random", re.I),
]


def is_excluded(path: Path) -> bool:
    return any(part in EXCLUDED_DIRS for part in path.parts)


def iter_code_files(root: Path) -> Iterable[Path]:
    for filepath in root.rglob('*'):
        if (filepath.is_file() and filepath.suffix in CODE_EXTENSIONS
                and not is_excluded(filepath)
                and filepath.resolve() != SELF_PATH):
            yield filepath


def is_comment_only(line: str) -> bool:
    stripped = line.strip()
    return stripped.startswith('//') or stripped.startswith('#') or stripped.startswith('*')


def nearby_safe_hint(lines: list[str], line_index: int) -> bool:
    start = max(0, line_index - 5)
    end = min(len(lines), line_index + 6)
    window = '\n'.join(lines[start:end])
    return any(pattern.search(window) for pattern in SAFE_HINTS)


def scan_file(filepath: Path) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    try:
        content = filepath.read_text(errors='ignore')
    except OSError as exc:
        return [{'severity': 'ERROR', 'category': 'read_error', 'file': str(filepath), 'message': str(exc)}]

    lines = content.splitlines()
    for line_num, line in enumerate(lines, 1):
        if is_comment_only(line):
            continue
        for category, patterns in PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    finding = {
                        'severity': SEVERITY.get(category, 'MEDIUM'),
                        'category': category,
                        'file': str(filepath),
                        'line': line_num,
                        'code': line.strip()[:180],
                    }
                    if nearby_safe_hint(lines, line_num - 1):
                        finding['note'] = 'Nearby safe-validation hint found; manually review before failing this finding.'
                    findings.append(finding)
                    break
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description='Scan code for risky file-upload patterns.')
    parser.add_argument('path', nargs='?', default='.', help='Project path to scan')
    parser.add_argument('--fail-on', choices=['LOW', 'MEDIUM', 'HIGH'], default='HIGH')
    args = parser.parse_args()

    severity_rank = {'LOW': 1, 'MEDIUM': 2, 'HIGH': 3, 'ERROR': 4}
    fail_threshold = severity_rank[args.fail_on]
    root = Path(args.path).resolve()

    findings: list[dict[str, object]] = []
    for filepath in iter_code_files(root):
        findings.extend(scan_file(filepath))

    if not findings:
        print('No file-upload security issues detected by heuristic scan.')
        return 0

    print(f"\n{'=' * 80}")
    print(f"FILE UPLOAD SECURITY REPORT - {len(findings)} FINDINGS")
    print(f"{'=' * 80}\n")
    should_fail = False
    for finding in findings:
        sev = str(finding.get('severity', 'MEDIUM')).upper()
        if severity_rank.get(sev, 2) >= fail_threshold:
            should_fail = True
        print(f"[{sev}] {finding.get('category')}")
        print(f"  File: {finding.get('file')}:{finding.get('line', '-')}")
        if finding.get('code'):
            print(f"  Code: {finding.get('code')}")
        if finding.get('note'):
            print(f"  Note: {finding.get('note')}")
        print()

    print('RECOMMENDATIONS:')
    print('1. Store uploads outside executable web roots.')
    print('2. Generate server-side random filenames; do not trust original names.')
    print('3. Validate content with magic bytes and safe re-encoding where possible.')
    print('4. Enforce file size, count, extension, MIME, and content-type policies.')
    print('5. Serve untrusted files from separate storage/CDN with safe headers.')
    print('6. Add malware scanning for risky/public upload workflows.')
    return 1 if should_fail else 0


if __name__ == '__main__':
    raise SystemExit(main())
