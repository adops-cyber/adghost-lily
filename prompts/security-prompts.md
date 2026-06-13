# Security Prompts

## Security Gate Prompt

Audit this project using the v1.4 security gate model. Classify findings as Critical, High, Medium, or Low. For each finding give evidence, affected files/routes, recommended fix, verification test, and deployment decision. Do not give exploit instructions.

## Auth Security Prompt

Review the authentication and authorization design. Create a role/permission matrix, identify missing ownership checks, rate limits, session risks, token risks, and required tests. Block deployment if auth is incomplete.

## API Security Prompt

Review every API endpoint. For each endpoint define visibility, auth requirement, permission requirement, owner rule, input schema, output schema, rate limit, audit log requirement, and abuse risk.

## Dependency Security Prompt

Review all dependencies. Identify unnecessary packages, risky packages, install scripts, hallucinated package risk, known-bad versions, missing lock files, and safer alternatives.

## File Upload Security Prompt

Design a secure upload system. Include allowed types, size limits, server-generated filenames, storage boundary, private/public access, download authorization, and rejection tests.

## SSRF Security Prompt

Review outbound URL fetching. Identify whether URLs are user-controlled. Propose allowlist, URL normalization, DNS/IP validation, redirect policy, timeouts, response limits, network isolation, and logs.
