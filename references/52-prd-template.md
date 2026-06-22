# 52 — PRD Template and Quality Gate

<tldr>A PRD is a decision document. It defines what will be built, why it matters, who it serves, and how success is measured.</tldr>

## Purpose

A PRD is a decision document. It defines **what** will be built, **why** it matters, **who** it serves, and **how success is measured**. It must not become a random feature wishlist.

## When to Load

Load this when the user asks for a PRD, product requirements, MVP scope, feature planning, or project definition.

## Required Output Sections

```md
# PRD — [Project Name]

## 1. Executive Summary
- Product name:
- Version:
- Date:
- Status: Draft | Review | Approved | Archived
- Target launch:
- Owner:

## 2. Problem Statement
[User type] struggles with [specific problem] because [root cause]. This causes [measurable negative outcome].

## 3. Goals and Objectives
- Goal 1:
- Goal 2:
- Goal 3:

## 4. Success Metrics
| Metric | Baseline | Target | Measurement Method |
|---|---:|---:|---|
| Activation | TBD | TBD | Analytics funnel |
| Conversion | TBD | TBD | Analytics/CRM |
| Performance | TBD | TBD | Observability/Lighthouse |

## 5. User Personas
For each persona:
- Role:
- Goal:
- Pain points:
- Current workaround:
- Success condition:

## 6. User Stories
Use: “As a [persona], I want [action], so that [benefit].”

### Must Have
### Should Have
### Could Have
### Won’t Have

## 7. Functional Requirements
Use testable language. One requirement = one behavior.

- The system shall...
- When [event], the system shall...
- If [error/unwanted condition], the system shall...

## 8. Non-Functional Requirements
- Performance:
- Reliability:
- Security:
- Accessibility:
- Maintainability:
- Scalability:
- Compliance, if relevant:

## 9. Constraints and Assumptions
### Constraints
- Budget:
- Timeline:
- Tech stack:
- Team:

### Assumptions to Validate
- Assumption:
- Validation method:

## 10. Out of Scope
Explicitly list what will not be built in V1.

## 11. Dependencies and Risks
| Risk/Dependency | Probability | Impact | Mitigation | Owner |
|---|---|---|---|---|

## 12. Open Questions
- [ ] Question — owner — deadline

## 13. Acceptance Criteria
Each must-have user story must have pass/fail acceptance criteria.
```

## Quality Gate: PRD → TRD

Do not proceed to TRD unless:

- The problem is stated before the solution.
- Must-have stories have acceptance criteria.
- Success metrics are measurable.
- Non-goals are explicit.
- Open questions that block architecture are identified.
- The MVP is smaller than the full vision.

## Prompt

```md
Create a strict PRD for this project.
Project context: [paste details]
Target users: [users]
Business goal: [goal]
Constraints: [budget/timeline/stack/team]

Include executive summary, problem statement, goals, success metrics, personas, MoSCoW user stories, functional requirements, NFRs, constraints, assumptions, out-of-scope, risks, open questions, and acceptance criteria.
Be strict: remove weak features and call out unclear assumptions.
```
