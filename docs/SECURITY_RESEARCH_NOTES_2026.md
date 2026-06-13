# Security Research Notes for v1.4

v1.4 adds stronger supply-chain, AI-agent, dependency, and no-deploy controls because modern software projects are increasingly exposed through packages, CI/CD, autonomous coding agents, and public APIs.

## Baselines

- OWASP Top 10:2025 for broad web application risk.
- OWASP API Security Top 10:2023 for API risk.

## Added Controls

- AI-suggested dependency verification
- known-bad package-version blocklist hooks
- install-script warnings
- least-privilege agent behavior
- secret scanning
- staged security gates
- incident response templates
