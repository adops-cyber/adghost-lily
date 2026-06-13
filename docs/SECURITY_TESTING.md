# Security Testing Guide

## Test Categories

- authentication negative tests
- authorization negative tests
- API schema validation tests
- file upload rejection tests
- dependency audit tests
- secret scan tests
- SSRF validation tests for URL-fetch features
- rate-limit tests
- security header tests
- backup/restore tests

## Suggested Local Commands

```bash
python3 scripts/check-secrets-patterns.py .
python3 scripts/check-dependencies-security.py .
python3 scripts/check-security.py .
python3 scripts/check-auth-security.py .
python3 scripts/check-ssrf-risk.py .
python3 scripts/check-file-upload-security.py .
```

These scripts are heuristic. Passing them does not prove security. Failing them requires review.
