# 18 — Defensive Attacker-Minded Review

<tldr>Find abuse cases before real users or bots do.</tldr>

## Goal

Find abuse cases before real users or bots do. This is defensive only.

## Abuse Case Questions

- Can users access another user’s records by changing an ID?
- Can a partner/client see data outside their tenant?
- Can a public endpoint be spammed?
- Can a bot create many accounts?
- Can file upload accept executable or dangerous content?
- Can frontend-only checks be bypassed?
- Can webhooks be replayed?
- Can an admin action happen without audit log?
- Can errors reveal secrets or stack traces?
- Can a compromised API key cause full damage?
- Can external API failure corrupt local state?
- Can a race condition duplicate payment/order/action?

## Mitigation Output

For each risk, return:

- risk;
- affected component;
- abuse path summary;
- impact;
- mitigation;
- test case;
- monitoring signal.

Do not provide unauthorized exploitation steps.

## Prompt

```md
Perform a defensive attacker-minded security review.
Project: [details]
Stack: [stack]
Flows/APIs: [details]

Find abuse cases across auth, authorization, APIs, database, file uploads, webhooks, public endpoints, admin actions, secrets, CORS, errors, rate limits, and external integrations.
For each issue give impact, mitigation, test case, and monitoring signal.
Do not give offensive exploitation instructions.
```
