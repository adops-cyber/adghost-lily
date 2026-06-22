<!-- Imported and integrated from uploaded v2.0 file: ANTI_HALLUCINATION.md. Use as scoped reference, not always-loaded context. -->

# 🔒 Anti-Hallucination Protocol v2.0

<tldr>AI agents hallucinate:</tldr>

## The Problem

AI agents hallucinate:
- **Fake packages**: `npm install react-hooks-utils` (doesn't exist)
- **Fake APIs**: `useAuth()` from a non-existent library
- **Fake syntax**: Invalid TypeScript patterns
- **Fake configs**: Wrong framework configuration keys
- **Fake file paths**: Referencing files that don't exist
- **Fake environment variables**: Inventing env var names

## The Solution: VERIFY BEFORE USE

### Rule 1: Package Verification Gate

**BEFORE installing ANY dependency, the AI MUST:**

```
1. Check if the package exists on the registry
2. Verify the latest stable version
3. Check weekly downloads (suspicious if < 100/week)
4. Verify the package name matches exactly
5. Check for typosquatting (e.g., lodash vs lodahs)
```

**Verification Script:**
```bash
# Use the built-in verification
./scripts/verify-package.sh <package-name>

# Or manually:
npm view <package-name> --json 2>/dev/null || echo "PACKAGE NOT FOUND"
```

**Forbidden Patterns:**
- ❌ `npm install <package>` without verification
- ❌ Using packages with < 50 weekly downloads
- ❌ Installing packages from unverified GitHub repos
- ❌ Using `@latest` without pinning version
- ❌ Installing multiple packages in one command without individual checks

### Rule 2: API Verification Gate

**BEFORE using ANY API, the AI MUST:**

```
1. Check the official documentation URL
2. Verify the function/method exists
3. Verify the signature matches
4. Check if it's deprecated
5. Verify the import path
```

**Fact Classification System:**

| Classification | Confidence | Action Required |
|----------------|------------|-----------------|
| `KNOWN_FROM_REPO` | 100% | File exists in current repo |
| `KNOWN_FROM_DOCS` | 95% | Official docs confirm |
| `KNOWN_FROM_USER` | 90% | User explicitly stated |
| `ASSUMPTION` | 50% | Must verify before use |
| `UNKNOWN` | 0% | Must research before use |

**Every API call must be tagged:**
```typescript
// KNOWN_FROM_DOCS: React 19 use() API
const data = use(promise);

// ASSUMPTION: Need to verify Next.js 15 API
// TODO: Verify before implementing
const result = await fetch('/api/data');
```

### Rule 3: Code Pattern Verification

**BEFORE generating code, the AI MUST check:**

```
1. Is this pattern in the project's existing codebase?
2. Is this pattern in the framework's official examples?
3. Is this pattern in the language's spec?
4. Has this pattern been tested in this project?
```

**Pattern Registry:**
Store verified patterns in `.memory/patterns.json`:
```json
{
  "patterns": [
    {
      "id": "auth-middleware-express",
      "verified": true,
      "source": "project-codebase",
      "file": "src/middleware/auth.ts",
      "description": "JWT auth middleware pattern"
    }
  ]
}
```

### Rule 4: Configuration Verification

**BEFORE modifying ANY config file, the AI MUST:**

```
1. Read the current config completely
2. Check official docs for valid keys
3. Verify the value type matches schema
4. Test the config with the tool's validation command
```

**Config Validation Commands:**
```bash
# TypeScript
tsc --noEmit

# ESLint
npx eslint . --max-warnings=0

# Prettier
npx prettier --check .

# Next.js
next lint

# Vite
vite build --mode analyze

# Docker
docker-compose config

# Kubernetes
kubectl apply --dry-run=client -f .
```

### Rule 5: File Path Verification

**BEFORE referencing ANY file path, the AI MUST:**

```
1. Check if the file exists
2. Use relative paths from the referencing file
3. Use path aliases defined in tsconfig/jsconfig
4. Never assume file location
```

**Path Resolution Protocol:**
```typescript
// ❌ BAD: Assuming file location
import { helper } from '../../../utils/helper';

// ✅ GOOD: Using path alias
import { helper } from '@/utils/helper';

// ✅ GOOD: Verified existence
// File exists: src/utils/helper.ts (confirmed via ls)
import { helper } from '@/utils/helper';
```

### Rule 6: Environment Variable Verification

**BEFORE using ANY env var, the AI MUST:**

```
1. Check .env.example for the variable name
2. Check .env.local (DO NOT COMMIT)
3. Verify the variable is documented
4. Provide default for development
```

**Env Var Registry:**
```
# .env.example (COMMITTED)
DB_CONNECTION_STRING=<LOCAL_DATABASE_URL>
JWT_SECRET=your-jwt-secret-here
API_BASE_URL=http://localhost:3000

# .env.local (GITIGNORED - real values)
DB_CONNECTION_STRING=<PRODUCTION_DATABASE_URL>
JWT_SECRET=super-secret-key
```

## Hallucination Detection Checklist

Before saying "done", the AI MUST run:

```
□ All imports resolve (no red squiggles)
□ All packages exist on registry
□ All APIs match official docs
□ All file paths exist
□ All env vars are documented
□ No syntax errors (tsc --noEmit passes)
□ No lint errors
□ Tests pass
□ Security scan passes
```

## Self-Correction Protocol

If the AI detects its own hallucination:

```
1. STOP immediately
2. Log the hallucination in .memory/hallucinations.json
3. Remove the hallucinated code
4. Research the correct approach
5. Verify the fix
6. Document the lesson learned
```

**Hallucination Log Format:**
```json
{
  "timestamp": "2026-06-12T16:50:00Z",
  "type": "fake_package",
  "hallucinated": "react-hooks-utils",
  "correct": "@uidotdev/usehooks",
  "stage": "frontend-implementation",
  "file": "src/components/UserCard.tsx",
  "lesson": "Always verify npm packages before install"
}
```

## Token-Saving Verification Strategy

Instead of loading full docs, use progressive verification:

```
Step 1: Check if pattern exists in project (0 tokens - file search)
Step 2: Check if pattern exists in memory (0 tokens - JSON read)
Step 3: Search official docs (minimal tokens - targeted query)
Step 4: Only if needed: load full reference (full tokens)
```

This reduces verification tokens by 70-90%.
