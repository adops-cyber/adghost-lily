# Security Strategy

v1.4 adds a staged defensive security gate layer.

## Strategy

- root agent files remain short
- detailed security references load only when relevant
- defensive controls are preferred over exploit details
- unresolved Critical/High findings block deploy recommendations
- AI agents must verify dependencies and avoid untrusted embedded instructions

## Security Appears In

- PRD: assets, actors, risks, misuse cases
- TRD: trust boundaries, auth, secrets, storage, logging
- repo blueprint: security directory, CI checks, templates
- implementation: validation, authorization, rate limits
- testing: negative tests and scanner gates
- launch: no-deploy decision
- maintenance: scans, alerts, incident response
