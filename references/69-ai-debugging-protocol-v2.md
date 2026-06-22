<!-- Imported and integrated from uploaded v2.0 file: DEBUGGING_PROTOCOL.md. Use as scoped reference, not always-loaded context. -->

# 🐛 AI Debugging Protocol v2.0

<tldr>AI agents must follow this EXACT decision tree when debugging.</tldr>

## The Debugging Decision Tree

AI agents must follow this EXACT decision tree when debugging. No guessing.

```
BUG REPORTED
    │
    ▼
┌─────────────────────────┐
│ Step 1: REPRODUCE       │
│ Run the failing test or │
│ reproduce the bug       │
└─────────────────────────┘
    │
    ├── CANNOT REPRODUCE → STOP. Ask user for more info.
    │
    ▼ CAN REPRODUCE
┌─────────────────────────┐
│ Step 2: CLASSIFY        │
│ What layer is affected? │
└─────────────────────────┘
    │
    ├── Frontend (UI/UX) → Go to FE Debug Path
    ├── Backend (API/DB) → Go to BE Debug Path
    ├── Infrastructure → Go to Infra Debug Path
    ├── Security → Go to Security Debug Path
    └── Unknown → Go to General Debug Path
    │
    ▼
┌─────────────────────────┐
│ Step 3: SEARCH MEMORY   │
│ Check if this bug or    │
│ similar bug exists in   │
│ project memory          │
└─────────────────────────┘
    │
    ├── FOUND IN MEMORY → Apply known fix
    │
    ▼ NOT FOUND
┌─────────────────────────┐
│ Step 4: CHECK DOCS      │
│ Verify against PRD,     │
│ TRD, API spec, DB       │
│ schema, security docs   │
└─────────────────────────┘
    │
    ├── DOCS SHOW DIFFERENT BEHAVIOR → Fix code to match docs
    │
    ▼ DOCS MATCH CURRENT CODE
┌─────────────────────────┐
│ Step 5: ISOLATE         │
│ Create minimal repro    │
│ that demonstrates bug   │
└─────────────────────────┘
    │
    ▼
┌─────────────────────────┐
│ Step 6: HYPOTHESIZE     │
│ Form 1-3 hypotheses     │
│ about root cause        │
└─────────────────────────┘
    │
    ▼
┌─────────────────────────┐
│ Step 7: TEST HYPOTHESIS │
│ Test each hypothesis    │
│ with minimal changes    │
└─────────────────────────┘
    │
    ├── HYPOTHESIS CONFIRMED → Fix root cause
    │
    ▼ ALL HYPOTHESES FAIL
┌─────────────────────────┐
│ Step 8: ESCALATE        │
│ Log to .memory/bugs     │
│ Ask user for help       │
└─────────────────────────┘
```

## Frontend Debug Path

```
Bug: UI not rendering correctly / Interaction broken / Style wrong
    │
    ▼
1. Check browser console for errors
2. Check React DevTools component tree
3. Check if props match expected types
4. Check if state updates correctly
5. Check if API returns expected data
6. Check if CSS selectors are correct
7. Check if event handlers are attached
8. Check for race conditions
    │
    ▼
FIX → Write test → Verify → Update memory
```

## Backend Debug Path

```
Bug: API returns wrong data / 500 error / Performance issue
    │
    ▼
1. Check server logs for error stack trace
2. Check if request matches API spec
3. Check if database query is correct
4. Check if auth/authorization passes
5. Check if business logic is correct
6. Check for N+1 queries
7. Check for race conditions
8. Check for memory leaks
    │
    ▼
FIX → Write test → Verify → Update memory
```

## Infrastructure Debug Path

```
Bug: Deployment fails / Service down / Performance degraded
    │
    ▼
1. Check deployment logs
2. Check resource usage (CPU, memory, disk)
3. Check network connectivity
4. Check database connections
5. Check environment variables
6. Check service health endpoints
7. Check load balancer status
8. Check recent deployments (rollback?)
    │
    ▼
FIX → Verify → Update memory
```

## Security Debug Path

```
Bug: Potential vulnerability / Security incident
    │
    ▼
1. STOP all work immediately
2. Assess severity (Critical/High/Medium/Low)
3. Check if exploit is active
4. Apply immediate mitigation if needed
5. Document in security log
6. Fix vulnerability
7. Run security scan
8. Verify fix
    │
    ▼
FIX → Security scan → Verify → Update memory → Incident report
```

## Debugging Rules for AI

### Rule 1: Never Guess
```
❌ "Maybe the issue is..."
✅ "The error at line 42 shows X, which means Y"
```

### Rule 2: Change One Thing at a Time
```
❌ Change 5 files at once
✅ Change 1 file, test, then next
```

### Rule 3: Add Logging, Not Assumptions
```
❌ "I think the value is null here"
✅ Add console.log(JSON.stringify(value)) and verify
```

### Rule 4: Write a Test First
```
❌ Fix the bug, then maybe write a test
✅ Write a failing test that reproduces the bug, then fix it
```

### Rule 5: Document in Memory
```
After fixing any bug, update .memory/bugs.json:
{
  "bug_id": "bug-001",
  "title": "Auth token not refreshing",
  "layer": "backend",
  "root_cause": "Missing await on token refresh",
  "fix": "Added await before refreshToken() call",
  "file": "src/middleware/auth.ts",
  "test_added": "auth.refresh.test.ts",
  "prevention": "Always use await with async functions"
}
```

## Common Bug Patterns & Solutions

| Pattern | Symptom | Solution |
|---------|---------|----------|
| Missing `await` | Promise returns before completion | Add `await` or `.then()` |
| `any` type abuse | Runtime errors in production | Add proper TypeScript types |
| State mutation | React not re-rendering | Use immutable updates |
| Race condition | Intermittent failures | Add proper locking/sequencing |
| Memory leak | Growing memory usage | Clear intervals/timeouts |
| N+1 query | Slow API responses | Use JOIN or data loader |
| XSS | User input in HTML | Sanitize with DOMPurify |
| SQL injection | Database errors | Use parameterized queries |
| CORS error | Frontend can't call API | Configure CORS properly |
| Env var missing | Undefined at runtime | Check .env.example |

## Debugging Memory Format

```json
{
  "bug_id": "bug-{timestamp}-{hash}",
  "reported_at": "2026-06-12T16:50:00Z",
  "resolved_at": "2026-06-12T17:15:00Z",
  "status": "resolved",
  "severity": "high",
  "layer": "backend",
  "component": "auth-service",
  "title": "JWT token expiration not handled",
  "description": "When JWT expires, API returns 500 instead of 401",
  "reproduction_steps": [
    "Login with valid credentials",
    "Wait for token to expire",
    "Make authenticated request",
    "Observe 500 error instead of 401"
  ],
  "root_cause": "Missing try-catch around jwt.verify()",
  "fix": {
    "description": "Wrap jwt.verify in try-catch, return 401 on TokenExpiredError",
    "files_changed": ["src/middleware/auth.ts"],
    "lines_changed": 5
  },
  "test": {
    "file": "src/middleware/auth.test.ts",
    "test_name": "should return 401 when token is expired"
  },
  "prevention": "Always handle JWT expiration explicitly",
  "related_bugs": []
}
```

## AI Debugging Checklist

```
□ Reproduced the bug
□ Classified the affected layer
□ Searched memory for similar bugs
□ Checked PRD/TRD/API/DB docs
□ Created minimal reproduction
□ Formed hypotheses
□ Tested hypotheses one at a time
□ Fixed root cause (not symptom)
□ Added test for the bug
□ Verified fix works
□ Updated bug memory
□ Ran quality gates
□ Documented prevention strategy
```
