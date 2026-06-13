#!/usr/bin/env python3
"""
Dependency Security Checker

Defensive guardrail for dependency review. It checks known malicious versions,
obvious slopsquatting indicators, lifecycle-script risk, and npm audit output.
It is not a replacement for Dependabot, OSV-Scanner, Snyk, Socket, or manual review.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

KNOWN_MALICIOUS: dict[str, set[str]] = {
    '@bitwarden/cli': {'2026.4.0'},
    'node-ipc': {'9.1.6', '9.2.3', '12.0.1'},
    'axios': {'1.14.1', '0.30.4'},
    'plain-crypto-js': {'4.2.1'},
}

SUSPICIOUS_SCRIPT_TERMS = [
    'curl ', 'wget ', 'Invoke-WebRequest', 'iwr ', 'powershell', 'bash -c', 'sh -c',
    'nc ', 'netcat', 'chmod +x', 'base64 -d', 'atob(', 'eval(', 'node -e',
    'process.env', '.npmrc', 'id_rsa', 'ssh-key', 'token', 'credential',
]

SEVERITY_RANK = {'INFO': 0, 'LOW': 1, 'MODERATE': 2, 'MEDIUM': 2, 'HIGH': 3, 'CRITICAL': 4, 'ERROR': 4}


def read_json(path: Path) -> dict[str, Any] | None:
    try:
        return json.loads(path.read_text())
    except FileNotFoundError:
        return None
    except json.JSONDecodeError as exc:
        return {'__error__': f'Invalid JSON in {path}: {exc}'}


def normalize_version(version: str | None) -> str:
    if not version:
        return ''
    return re.sub(r'^[\^~<>=\s]+', '', str(version).strip())


def package_json_dependencies(project_path: Path) -> dict[str, str]:
    data = read_json(project_path / 'package.json')
    if not data or '__error__' in data:
        return {}
    deps: dict[str, str] = {}
    for section in ('dependencies', 'devDependencies', 'optionalDependencies', 'peerDependencies'):
        raw = data.get(section, {})
        if isinstance(raw, dict):
            deps.update({str(name): str(version) for name, version in raw.items()})
    return deps


def package_lock_packages(project_path: Path) -> dict[str, dict[str, Any]]:
    data = read_json(project_path / 'package-lock.json')
    if not data or '__error__' in data:
        return {}
    packages = data.get('packages', {})
    return packages if isinstance(packages, dict) else {}


def check_known_malicious(project_path: Path) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []

    for pkg_name, declared_version in package_json_dependencies(project_path).items():
        version = normalize_version(declared_version)
        if pkg_name in KNOWN_MALICIOUS and version in KNOWN_MALICIOUS[pkg_name]:
            findings.append({
                'severity': 'CRITICAL',
                'type': 'known_malicious_declared_dependency',
                'package': pkg_name,
                'version': declared_version,
                'action': 'Remove immediately, rotate credentials, inspect build logs and lockfile.',
            })

    for pkg_path, pkg_info in package_lock_packages(project_path).items():
        if not isinstance(pkg_info, dict) or 'node_modules/' not in pkg_path:
            continue
        pkg_name = pkg_path.split('node_modules/')[-1]
        version = normalize_version(str(pkg_info.get('version', '')))
        if pkg_name in KNOWN_MALICIOUS and version in KNOWN_MALICIOUS[pkg_name]:
            findings.append({
                'severity': 'CRITICAL',
                'type': 'known_malicious_locked_dependency',
                'package': pkg_name,
                'version': version,
                'path': pkg_path,
                'action': 'Remove immediately, rotate credentials, inspect install environment.',
            })
    return findings


def check_lifecycle_scripts(project_path: Path) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    data = read_json(project_path / 'package.json')
    if data and isinstance(data.get('scripts'), dict):
        for script_name, script_body in data['scripts'].items():
            if script_name in {'preinstall', 'install', 'postinstall', 'prepublish', 'prepare'}:
                findings.append({
                    'severity': 'MEDIUM',
                    'type': 'project_lifecycle_script_requires_review',
                    'script': script_name,
                    'content': str(script_body)[:220],
                    'action': 'Review before allowing automated installs in CI/agents.',
                })
            lowered = str(script_body).lower()
            for term in SUSPICIOUS_SCRIPT_TERMS:
                if term.lower() in lowered:
                    findings.append({
                        'severity': 'HIGH',
                        'type': 'suspicious_project_script_term',
                        'script': script_name,
                        'term': term,
                        'content': str(script_body)[:220],
                        'action': 'Manual security review required.',
                    })
                    break
    return findings


def check_slopsquatting_risk(project_path: Path) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    for pkg_name, declared_version in package_json_dependencies(project_path).items():
        clean_name = pkg_name.split('/')[-1] if pkg_name.startswith('@') else pkg_name
        flags: list[str] = []
        if '-' in clean_name and len(clean_name) > 30:
            flags.append('unusually_long_hyphenated_name')
        if clean_name.count('-') > 4:
            flags.append('excessive_hyphens')
        if re.search(r'(official|sdk|client|api|wrapper|helper|toolkit)$', clean_name) and len(clean_name) > 24:
            flags.append('generic_ai-suggested_style_name')
        if re.search(r'\d', clean_name) and not re.search(r'(2|3)d|i18n|l10n|sha\d|md5|v\d$', clean_name, re.I):
            flags.append('unexpected_digit_in_name')
        if declared_version in {'*', 'latest'}:
            flags.append('unpinned_or_latest_version')
        if flags:
            findings.append({
                'severity': 'MEDIUM',
                'type': 'slopsquatting_or_dependency_review_risk',
                'package': pkg_name,
                'version': declared_version,
                'flags': ', '.join(flags),
                'action': 'Verify package existence, maintainer, age, downloads, repository, and necessity before install.',
            })
    return findings


def check_npm_audit(project_path: Path, skip_network: bool) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    if skip_network:
        return findings
    if not (project_path / 'package.json').exists():
        return findings
    if shutil.which('npm') is None:
        return [{'severity': 'INFO', 'type': 'npm_audit_skipped', 'reason': 'npm not found'}]

    try:
        result = subprocess.run(
            ['npm', 'audit', '--json'],
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=90,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return [{'severity': 'ERROR', 'type': 'npm_audit_timeout', 'action': 'Run npm audit manually.'}]
    except OSError as exc:
        return [{'severity': 'INFO', 'type': 'npm_audit_skipped', 'reason': str(exc)}]

    if not result.stdout.strip():
        if result.returncode not in (0,):
            findings.append({'severity': 'INFO', 'type': 'npm_audit_no_output', 'stderr': result.stderr.strip()[:300]})
        return findings

    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        return [{'severity': 'ERROR', 'type': 'npm_audit_json_parse_error', 'message': str(exc), 'stderr': result.stderr.strip()[:300]}]

    vulnerabilities = data.get('vulnerabilities', {})
    if not isinstance(vulnerabilities, dict):
        return findings

    for _vuln_id, vuln_data in vulnerabilities.items():
        if not isinstance(vuln_data, dict):
            continue
        via_items = []
        for item in vuln_data.get('via', []):
            if isinstance(item, dict):
                via_items.append(item.get('title') or item.get('source') or 'unknown advisory')
            else:
                via_items.append(str(item))
        findings.append({
            'severity': str(vuln_data.get('severity', 'UNKNOWN')).upper(),
            'type': 'npm_audit_vulnerability',
            'package': vuln_data.get('name'),
            'range': vuln_data.get('range'),
            'fixAvailable': vuln_data.get('fixAvailable', False),
            'via': '; '.join(via_items[:5]),
        })
    return findings


def should_fail(findings: list[dict[str, Any]], fail_on: str) -> bool:
    threshold = SEVERITY_RANK[fail_on.upper()]
    return any(SEVERITY_RANK.get(str(f.get('severity', 'LOW')).upper(), 1) >= threshold for f in findings)


def main() -> int:
    parser = argparse.ArgumentParser(description='Scan dependency manifests for obvious supply-chain risks.')
    parser.add_argument('path', nargs='?', default='.', help='Project path to scan')
    parser.add_argument('--skip-network', action='store_true', help='Skip npm audit/network-dependent checks')
    parser.add_argument('--fail-on', choices=['MEDIUM', 'HIGH', 'CRITICAL'], default='HIGH')
    args = parser.parse_args()

    project_path = Path(args.path).resolve()
    print(f'Scanning {project_path} for dependency security issues...\n')

    findings: list[dict[str, Any]] = []
    findings.extend(check_known_malicious(project_path))
    findings.extend(check_lifecycle_scripts(project_path))
    findings.extend(check_slopsquatting_risk(project_path))
    findings.extend(check_npm_audit(project_path, skip_network=args.skip_network))

    if not findings:
        print('No dependency security issues found by heuristic scan.')
        return 0

    print(f"{'=' * 80}")
    print('DEPENDENCY SECURITY REPORT')
    print(f"{'=' * 80}\n")
    for finding in findings:
        sev = str(finding.get('severity', 'INFO')).upper()
        print(f'[{sev}] {finding.get("type", "unknown")}')
        for key, value in finding.items():
            if key not in {'severity', 'type'}:
                print(f'  {key}: {value}')
        print()

    print('RECOMMENDATIONS:')
    print('1. Remove/upgrade Critical and High risk dependencies before deploy.')
    print('2. Verify every new AI-suggested package before installation.')
    print('3. Commit lockfiles and avoid latest/* ranges.')
    print('4. Review lifecycle scripts before CI or agent execution.')
    print('5. Use Dependabot/OSV/Snyk/Socket-style tooling for deeper coverage.')
    return 1 if should_fail(findings, args.fail_on) else 0


if __name__ == '__main__':
    raise SystemExit(main())
