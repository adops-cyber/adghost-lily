<!-- Imported and integrated from uploaded v2.0 file: MEMORY_SYSTEM.md. Use as scoped reference, not always-loaded context. -->

# 🧠 Memory System v2.0

<tldr>AI agents forget:</tldr>

## The Memory Problem

AI agents forget:
- Project architecture decisions
- Coding patterns used
- Bugs encountered and fixed
- Why certain choices were made
- Current stage and progress

## Memory Architecture

### Tier 1: Hot Memory (Always Loaded)
**Size:** ~500 tokens
**Content:**
- Current stage
- Current task
- Recent decisions
- Active files

**File:** `.memory/hot-memory.json`

```json
{
  "current_stage": 12,
  "current_task": "Implement UserProfile component",
  "active_files": [
    "src/components/UserProfile.tsx",
    "src/hooks/useUser.ts",
    "src/types/user.ts"
  ],
  "recent_decisions": [
    "Using React Query for server state",
    "Using Zustand for client state",
    "User avatar from Gravatar fallback"
  ],
  "blockers": [],
  "last_updated": "2026-06-12T16:50:00Z"
}
```

### Tier 2: Session Memory (Loaded on Demand)
**Size:** ~2,000 tokens
**Content:**
- Full session history
- Files modified this session
- Tests written this session
- Bugs fixed this session

**File:** `.memory/session-memory.json`

```json
{
  "session_id": "sess-20260612-001",
  "started_at": "2026-06-12T14:00:00Z",
  "files_modified": [
    {
      "file": "src/components/UserProfile.tsx",
      "changes": "Added avatar, bio, edit form",
      "lines_added": 45,
      "lines_removed": 12
    }
  ],
  "tests_added": [
    "src/components/UserProfile.test.tsx"
  ],
  "bugs_fixed": [
    {
      "bug_id": "bug-001",
      "description": "Avatar not loading on slow connections",
      "fix": "Added fallback placeholder"
    }
  ],
  "decisions_made": [
    {
      "decision": "Use optimistic updates for profile edit",
      "reason": "Better UX, low risk",
      "reversible": true
    }
  ]
}
```

### Tier 3: Deep Memory (Loaded Rarely)
**Size:** ~5,000 tokens
**Content:**
- Project architecture
- Database schema
- API contracts
- Security model
- Coding patterns
- Bug history
- Tech stack decisions

**Files:**
```
.memory/
├── architecture.json       # System architecture
├── patterns.json           # Verified code patterns
├── bugs.json               # Bug history & lessons
├── decisions.json          # Architecture decisions (ADRs)
├── api-contracts.json      # API documentation
├── db-schema.json          # Database schema
├── security-model.json     # Security configuration
└── stack.json              # Tech stack with versions
```

## Memory Operations

### Save Memory
```
When to save:
- After completing a stage
- After fixing a bug
- After making an architecture decision
- After adding a new pattern
- Before ending session
```

### Load Memory
```
Priority order:
1. Hot memory (always)
2. Session memory (if continuing session)
3. Relevant deep memory (architecture, patterns, bugs)
4. Full deep memory (only for architecture discussions)
```

### Search Memory
```bash
# Search for patterns
./scripts/memory/search-memory.sh "auth pattern"

# Search for bugs
./scripts/memory/search-memory.sh "JWT"

# Search for decisions
./scripts/memory/search-memory.sh "database"
```

### Compress Memory
```bash
# When memory gets too large
./scripts/memory/compress-memory.js

# Rules:
# - Keep last 10 bugs in detail
# - Summarize older bugs
# - Keep all architecture decisions
# - Keep all API contracts
# - Summarize old sessions
```

## Memory Schema

### Architecture Memory
```json
{
  "project": "my-app",
  "architecture": {
    "type": "fullstack-monolith",
    "frontend": {
      "framework": "Next.js 15",
      "state_management": "Zustand + React Query",
      "styling": "Tailwind CSS",
      "components": "shadcn/ui + custom"
    },
    "backend": {
      "framework": "Next.js API Routes",
      "auth": "NextAuth.js v5",
      "validation": "Zod",
      "api_style": "REST"
    },
    "database": {
      "type": "PostgreSQL",
      "orm": "Prisma",
      "hosting": "Supabase"
    },
    "deployment": {
      "platform": "Vercel",
      "ci_cd": "GitHub Actions",
      "monitoring": "Vercel Analytics + Sentry"
    }
  },
  "decisions": [
    {
      "id": "adr-001",
      "date": "2026-06-10",
      "title": "Use Next.js over Express + React",
      "context": "Need SSR for SEO, simpler deployment",
      "decision": "Use Next.js App Router",
      "consequences": "Tighter coupling, but faster development"
    }
  ]
}
```

### Patterns Memory
```json
{
  "patterns": [
    {
      "id": "pattern-auth-middleware",
      "name": "Auth Middleware Pattern",
      "category": "security",
      "verified": true,
      "files": ["src/middleware/auth.ts"],
      "description": "JWT verification with role checking",
      "usage_count": 5,
      "last_used": "2026-06-12T16:00:00Z"
    },
    {
      "id": "pattern-api-handler",
      "name": "API Handler Pattern",
      "category": "backend",
      "verified": true,
      "files": ["src/lib/api-handler.ts"],
      "description": "Wrapped handler with error handling and validation",
      "usage_count": 12,
      "last_used": "2026-06-12T15:30:00Z"
    }
  ]
}
```

### Bugs Memory
```json
{
  "bugs": [
    {
      "id": "bug-001",
      "title": "Race condition in user update",
      "severity": "high",
      "status": "fixed",
      "root_cause": "Two simultaneous updates overwriting each other",
      "fix": "Added optimistic locking with version field",
      "prevention": "Always use versioning for concurrent updates",
      "files": ["src/services/user.ts"],
      "date_fixed": "2026-06-11"
    }
  ]
}
```

## Memory Auto-Save

The AI auto-saves memory after:
```
- Every 30 minutes of work
- After completing a file
- After fixing a bug
- After making a decision
- Before running a command
- On user request: "save memory"
```

## Memory for New Sessions

When starting a new session:
```
1. Read .memory/current-stage.json
2. Read .memory/hot-memory.json
3. Read .memory/architecture.json
4. Search .memory/patterns.json for relevant patterns
5. Search .memory/bugs.json for related bugs
6. Load ONLY relevant context (not all memory)
```

## Token-Saving Memory Strategy

```
Instead of: "We decided to use React Query for server state management
              because it handles caching, deduplication, and background
              updates automatically. We chose it over SWR because of
              the devtools and TypeScript support."

Use: "ADR-003: React Query > SWR (caching, devtools, TS)"

The AI can look up ADR-003 if needed, but doesn't need the full text in context.
```

## Memory Pruning

To prevent memory bloat:
```
- Sessions older than 30 days: summarize to 100 tokens
- Bugs older than 90 days: keep title + fix only
- Patterns unused for 60 days: mark as deprecated
- Decisions: never delete, but compress
- Auto-prune runs weekly
```
