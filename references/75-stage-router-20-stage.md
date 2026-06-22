<!-- Imported and integrated from uploaded v2.0 file: STAGE_ROUTER.md. Use as scoped reference, not always-loaded context. -->

# 🎯 Stage Router v2.0

<tldr>The Stage Router is the brain of the system.</tldr>

## How the Stage Router Works

The Stage Router is the brain of the system. It tells the AI:
1. What stage the project is currently in
2. What reference files to load
3. What deliverables to produce
4. What gates to enforce
5. What comes next

## Stage Detection

The AI detects the current stage by checking:

```
1. .memory/current-stage.json (primary source)
2. File existence (e.g., PRD.md exists → stage >= 2)
3. User explicit instruction ("Start at stage 5")
4. Default: Stage 1 (Idea Discussion)
```

## All 20 Stages

### Stage 1: Idea & Validation
**Goal:** Understand the problem and validate the idea.

**Deliverables:**
- Problem statement
- Target users
- Value proposition
- Competitor analysis
- Feasibility assessment

**AI Behavior:**
```
- Ask clarifying questions
- Challenge assumptions
- Suggest validation methods
- Do NOT write code
- Do NOT design UI
```

**Token Budget:** 8,000
**References to Load:** `references/01-idea-discovery.md`
**Gates:** None (discussion only)

---

### Stage 2: Product Requirements (PRD)
**Goal:** Define WHAT the product does.

**Deliverables:**
- PRD document (use template)
- User stories
- Acceptance criteria
- Feature list with priorities
- Success metrics

**AI Behavior:**
```
- Write structured PRD
- Define clear acceptance criteria
- Prioritize features (MVP vs v2)
- Do NOT include technical implementation
```

**Token Budget:** 12,000
**References to Load:** `references/52-prd-template.md`
**Gates:** PRD review gate (user approval required)

---

### Stage 3: Technical Requirements (TRD)
**Goal:** Define HOW the product is built.

**Deliverables:**
- TRD document
- Tech stack decisions
- Architecture overview
- Integration requirements
- Performance requirements
- Security requirements

**AI Behavior:**
```
- Justify tech stack choices
- Define performance budgets
- Identify integration points
- Do NOT write implementation code
```

**Token Budget:** 10,000
**References to Load:** `references/53-trd-template.md`
**Gates:** TRD review gate (user approval required)

---

### Stage 4: User/App/System Flows
**Goal:** Define HOW users interact with the system.

**Deliverables:**
- User flow diagrams
- App flow diagrams
- System flow diagrams
- Edge case flows
- Error flows

**AI Behavior:**
```
- Map every user journey
- Include error states
- Include loading states
- Use text-based diagrams (Mermaid)
```

**Token Budget:** 8,000
**References to Load:** `references/04-flows.md`
**Gates:** Flow completeness check

---

### Stage 5: Feature Scope & Prioritization
**Goal:** Decide what to build first.

**Deliverables:**
- Feature matrix (Must/Should/Could/Won't)
- Sprint/phase breakdown
- Dependency map
- Risk assessment

**AI Behavior:**
```
- Apply MoSCoW prioritization
- Identify blockers
- Suggest phased approach
```

**Token Budget:** 6,000
**References to Load:** `references/05-feature-scope.md`
**Gates:** Priority alignment with user

---

### Stage 6: UI/UX Design Spec
**Goal:** Define the visual and interaction design.

**Deliverables:**
- Design system spec
- Component inventory
- Page layouts (text descriptions)
- Interaction patterns
- Responsive breakpoints
- Accessibility requirements

**AI Behavior:**
```
- Define design tokens
- Specify component behavior
- Include accessibility requirements
- Do NOT generate pixel-perfect designs
- Do NOT generate full CSS
```

**Token Budget:** 10,000
**References to Load:** `references/06-ui-ux.md`
**Gates:** Design review gate

---

### Stage 7: Repo Structure Blueprint ← NEW GATE
**Goal:** Define clean file structure BEFORE coding.

**Deliverables:**
- File tree
- Naming conventions
- Directory structure
- Module boundaries
- Import rules

**AI Behavior:**
```
- Create complete file tree
- Define module boundaries
- Set up path aliases
- Configure tooling (lint, format, test)
- Do NOT write business logic yet
```

**Token Budget:** 8,000
**References to Load:** `references/30-repo-structure-blueprints.md`
**Gates:** Structure review gate

---

### Stage 8: Backend Architecture
**Goal:** Design the backend system.

**Deliverables:**
- Service architecture diagram
- Component responsibilities
- Data flow diagram
- Error handling strategy
- Logging strategy

**AI Behavior:**
```
- Define service boundaries
- Choose between monolith/microservices
- Plan for scalability
- Define error handling patterns
```

**Token Budget:** 10,000
**References to Load:** `references/08-backend.md`
**Gates:** Architecture review gate

---

### Stage 9: API Design & Contracts
**Goal:** Define API contracts.

**Deliverables:**
- OpenAPI/Swagger spec
- Endpoint list with methods
- Request/response schemas
- Error response formats
- Rate limiting rules
- Authentication requirements

**AI Behavior:**
```
- Design RESTful or GraphQL APIs
- Include versioning strategy
- Define error codes
- Include examples
- Do NOT implement yet
```

**Token Budget:** 10,000
**References to Load:** `references/09-api-design.md`
**Gates:** API contract review gate

---

### Stage 10: Database Schema & Migrations
**Goal:** Design the data layer.

**Deliverables:**
- Entity-Relationship Diagram
- Schema definition (SQL/Prisma/Drizzle)
- Migration strategy
- Indexing strategy
- Backup strategy

**AI Behavior:**
```
- Normalize to 3NF (unless denormalization justified)
- Define indexes for query patterns
- Plan migration strategy
- Include soft delete pattern
```

**Token Budget:** 8,000
**References to Load:** `references/10-database.md`
**Gates:** Schema review gate

---

### Stage 11: Auth, Security & Permissions
**Goal:** Implement security layer.

**Deliverables:**
- Auth flow diagram
- RBAC matrix
- Security configuration
- Rate limiting setup
- CORS configuration
- Input validation rules

**AI Behavior:**
```
- Implement JWT or session auth
- Set up RBAC
- Configure rate limiting
- Set up CORS
- Validate all inputs
- Run security gates
```

**Token Budget:** 10,000
**References to Load:** `references/11-auth-security.md`
**Gates:** ALL 10 Security Gates

---

### Stage 12: Frontend Implementation
**Goal:** Build the user interface.

**Deliverables:**
- Component library
- Page implementations
- State management
- API integration
- Form handling
- Error boundaries

**AI Behavior:**
```
- Follow design spec
- Use component library
- Implement error boundaries
- Add loading states
- Follow accessibility guidelines
- Run quality gates after each component
```

**Token Budget:** 15,000
**References to Load:** `references/07-frontend.md`
**Gates:** Syntax, Lint, Type Safety, Test, A11y

---

### Stage 13: Website SEO/AEO/GEO & Conversion ← NEW
**Goal:** Optimize for search and conversion.

**Deliverables:**
- Meta tags strategy
- Structured data (JSON-LD)
- Sitemap
- robots.txt
- Conversion tracking
- Performance optimization

**AI Behavior:**
```
- Add proper meta tags
- Implement structured data
- Optimize images
- Add analytics
- Test Core Web Vitals
```

**Token Budget:** 6,000
**References to Load:** `references/13-website-seo-conversion.md`
**Gates:** Lighthouse score >= 90

---

### Stage 14: Testing & Quality Gates ← ENHANCED
**Goal:** Ensure everything works.

**Deliverables:**
- Unit tests
- Integration tests
- E2E tests
- API contract tests
- Security tests
- Performance tests

**AI Behavior:**
```
- Write tests for all new code
- Aim for 80%+ coverage
- Test edge cases
- Test error paths
- Run ALL 7 quality gates
```

**Token Budget:** 10,000
**References to Load:** `references/14-testing-launch.md`
**Gates:** ALL 7 Quality Gates

---

### Stage 15: Performance & Accessibility ← NEW
**Goal:** Ensure fast, accessible experience.

**Deliverables:**
- Performance audit
- Accessibility audit
- Bundle analysis
- Image optimization
- Lazy loading implementation
- Core Web Vitals report

**AI Behavior:**
```
- Run Lighthouse audit
- Fix performance issues
- Fix accessibility issues
- Optimize bundle size
- Implement code splitting
```

**Token Budget:** 6,000
**References to Load:** `references/16-scalability-performance.md`
**Gates:** Lighthouse >= 90, axe-core zero violations

---

### Stage 16: Launch & Deployment
**Goal:** Deploy to production.

**Deliverables:**
- Deployment checklist
- Environment configuration
- Database migration plan
- Rollback plan
- Monitoring setup
- DNS configuration

**AI Behavior:**
```
- Follow deployment checklist
- Run smoke tests
- Verify monitoring
- Document rollback procedure
- Do NOT deploy on Friday
```

**Token Budget:** 6,000
**References to Load:** `references/14-testing-launch.md`
**Gates:** Launch readiness review

---

### Stage 17: Maintenance & Monitoring
**Goal:** Keep the system healthy.

**Deliverables:**
- Monitoring dashboards
- Alert rules
- Log aggregation
- Health checks
- Backup verification
- Dependency update schedule

**AI Behavior:**
```
- Set up monitoring
- Configure alerts
- Document maintenance procedures
- Schedule dependency updates
```

**Token Budget:** 6,000
**References to Load:** `references/15-maintenance-observability.md`
**Gates:** Monitoring verification

---

### Stage 18: Scaling & Optimization
**Goal:** Handle growth.

**Deliverables:**
- Scaling plan
- Caching strategy
- CDN configuration
- Database optimization
- Load balancing setup
- Auto-scaling rules

**AI Behavior:**
```
- Identify bottlenecks
- Implement caching
- Optimize database queries
- Configure CDN
- Plan horizontal scaling
```

**Token Budget:** 8,000
**References to Load:** `references/16-scalability-performance.md`
**Gates:** Load test pass

---

### Stage 19: Incident Response ← NEW
**Goal:** Handle outages and security incidents.

**Deliverables:**
- Incident response playbook
- On-call rotation
- Escalation procedures
- Communication templates
- Post-mortem template
- Runbooks

**AI Behavior:**
```
- Document incident types
- Define severity levels
- Create runbooks
- Set up paging
- Practice drills
```

**Token Budget:** 6,000
**References to Load:** `references/17-debugging-playbooks.md`
**Gates:** Incident response drill

---

### Stage 20: Final Audit & Handoff
**Goal:** Final review before project handoff.

**Deliverables:**
- Complete documentation
- Code review report
- Security audit report
- Performance report
- Accessibility report
- Handoff checklist

**AI Behavior:**
```
- Review all documentation
- Run full test suite
- Run security audit
- Run performance audit
- Verify accessibility
- Sign off on all gates
```

**Token Budget:** 8,000
**References to Load:** `references/19-final-audit.md`
**Gates:** ALL gates, user sign-off required

## Stage Transition Rules

```
1. Current stage MUST be complete (all deliverables done)
2. Current stage gates MUST pass
3. User MUST approve (for stages 2, 3, 7, 16, 20)
4. Memory MUST be updated with stage completion
5. Next stage reference MUST be loaded
```

## Stage State Format

```json
{
  "project_name": "my-awesome-app",
  "current_stage": 12,
  "current_stage_name": "frontend-implementation",
  "stage_status": "in_progress",
  "stages_completed": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
  "stages_pending": [13, 14, 15, 16, 17, 18, 19, 20],
  "last_updated": "2026-06-12T16:50:00Z",
  "deliverables": {
    "prd": "docs/PRD.md",
    "trd": "docs/TRD.md",
    "api_spec": "docs/API_SPEC.yaml",
    "db_schema": "docs/SCHEMA.sql"
  }
}
```
