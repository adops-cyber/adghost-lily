<!-- Imported and integrated from uploaded v2.0 file: TOKEN_BUDGET.md. Use as scoped reference, not always-loaded context. -->

# 💰 Token Budget System v2.0

<tldr>AI agents waste tokens by:</tldr>

## Why Token Budgets Matter

AI agents waste tokens by:
- Loading entire skill files when only 10% is relevant
- Re-reading the same files repeatedly
- Generating verbose explanations instead of code
- Including unnecessary context in prompts

## Per-Stage Token Budgets

| Stage | Max Tokens | Budget Strategy |
|-------|-----------|-----------------|
| 1. Idea Discussion | 8,000 | Focused Q&A, no code |
| 2. PRD | 12,000 | Structured doc, no implementation details |
| 3. TRD | 10,000 | Technical decisions, no code |
| 4. Flows | 8,000 | Diagrams + descriptions |
| 5. Feature Scope | 6,000 | List + priority matrix |
| 6. UI/UX | 10,000 | Mock descriptions, no pixel-perfect specs |
| 7. Repo Blueprint | 8,000 | File tree + conventions |
| 8. Backend Architecture | 10,000 | Diagram + component list |
| 9. API Design | 10,000 | OpenAPI spec, no implementation |
| 10. Database Schema | 8,000 | SQL/Prisma schema, no seed data |
| 11. Auth/Security | 10,000 | Security model + config |
| 12. Frontend Implementation | 15,000 | Code + tests (largest budget) |
| 13. SEO/Conversion | 6,000 | Meta tags + structure |
| 14. Testing | 10,000 | Test plan + test code |
| 15. Performance | 6,000 | Budgets + metrics |
| 16. Launch | 6,000 | Checklist + commands |
| 17. Maintenance | 6,000 | Schedule + procedures |
| 18. Scaling | 8,000 | Architecture changes |
| 19. Incident Response | 6,000 | Playbooks + runbooks |
| 20. Final Audit | 8,000 | Review + sign-off |

## Token-Saving Rules

### Rule 1: Progressive Disclosure

```
Layer 1 (always loaded): Stage name + current task (~100 tokens)
Layer 2 (on-demand): Relevant reference file (~2,000 tokens)
Layer 3 (rarely): Full documentation (~10,000 tokens)
```

### Rule 2: Context Compression

**Before sending context to AI:**
```
1. Remove commented-out code
2. Remove console.log statements
3. Remove empty lines (keep readability)
4. Use path aliases instead of full paths
5. Reference patterns by ID instead of full code
```

### Rule 3: Memory-First Loading

```
1. Check .memory/current-stage.json (50 tokens)
2. Check .memory/architecture.json (200 tokens)
3. Check .memory/patterns.json (300 tokens)
4. Only then load full references
```

### Rule 4: Scoped Rule Loading

**Cursor Rules Example:**
```
# Only load the rule for current stage
# If stage = "frontend-implementation", only load:
.cursor/rules/20-frontend.mdc

# Do NOT load:
.cursor/rules/40-database.mdc
.cursor/rules/50-security.mdc
```

### Rule 5: File Chunking

**When reading large files:**
```
1. Read file structure first (grep for exports)
2. Read only the function being modified
3. Read imports separately
4. Never read entire file if modifying 5 lines
```

## Token Budget Enforcement

**If AI exceeds budget:**
```
1. Stop current operation
2. Summarize progress in 200 tokens
3. Save state to .memory/session.json
4. Ask user to continue or simplify
```

**Budget Tracking:**
```json
{
  "session_id": "sess-20260612-001",
  "stage": "frontend-implementation",
  "budget_allocated": 15000,
  "budget_used": 8200,
  "budget_remaining": 6800,
  "operations": [
    {"operation": "read-prd", "tokens": 800},
    {"operation": "generate-component", "tokens": 2400},
    {"operation": "write-tests", "tokens": 1800},
    {"operation": "refactor-utils", "tokens": 1200},
    {"operation": "verify-build", "tokens": 2000}
  ]
}
```

## Token Optimization Checklist

```
□ Loaded only current stage reference
□ Used memory instead of re-reading files
□ Compressed context before sending
□ Used pattern IDs instead of full code
□ Chunked large files
□ Summarized instead of verbose explanations
□ Used code over prose when possible
□ Removed unnecessary comments from context
```
