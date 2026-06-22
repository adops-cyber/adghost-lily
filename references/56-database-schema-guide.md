# 56 — Database Schema Design Guide

<tldr>Design a schema that matches real workflows, protects data integrity, supports query patterns, and can be maintained over time.</tldr>

## Purpose

Design a schema that matches real workflows, protects data integrity, supports query patterns, and can be maintained over time.

## Core Principles

- Start normalized; denormalize only after measured need.
- Use explicit relationships and foreign keys.
- Use constraints to prevent invalid states.
- Index actual query patterns, not guesses.
- Separate internal IDs from public IDs when needed.
- Treat multi-tenancy as a security boundary.
- Every important admin/business action needs an audit trail.

## Required Schema Output

```md
# Database Design — [Project]

## 1. Entities and Relationships
| Entity | Purpose | Relationships |

## 2. Tables
For each table:
- Name:
- Purpose:
- Columns:
- Primary key:
- Public identifier:
- Foreign keys:
- Unique constraints:
- Check constraints:
- Indexes:
- Soft delete? why/why not:
- Audit fields:

## 3. Status Fields / State Machines
| Table | Field | Allowed Values | Transition Rules |

## 4. Query Patterns
| Query | Tables | Filters | Sort | Expected Index |

## 5. Access Rules
- Tenant isolation:
- RLS/policies:
- Admin access:
- Partner/client access:

## 6. Migration Plan
- Initial migration:
- Rollback strategy:
- Seed data:
- Backfill strategy:

## 7. Backup and Restore
- Backup frequency:
- Retention:
- Restore test schedule:
```

## Recommended Defaults

- Use `timestamptz`/timezone-aware timestamps.
- Add `created_at` and `updated_at` consistently.
- Use soft deletes only when recovery/audit matters.
- Index foreign keys and common filters.
- Use check constraints for status/enum-like fields.
- Avoid JSON columns for core relational data.
- Use JSON/JSONB only for flexible metadata.

## Multi-Tenancy Options

- Row-level security: practical default for many B2B apps.
- Schema per tenant: stronger isolation, harder migrations.
- Database per tenant: strongest isolation, highest operational burden.

## Quality Gate: DB → API/Implementation

Do not proceed unless:

- All API operations can be supported by the schema.
- Indexes match known query patterns.
- Tenant/ownership access rules are defined.
- Status fields have allowed values and transitions.
- Migrations and backup strategy exist.

## Prompt

```md
Design the database schema for this project.
Project context: [paste]
User roles/permissions: [paste]
Core flows: [paste]

Include entities, tables, columns, relationships, constraints, indexes, status fields, audit logs, tenant isolation/RLS/access rules, migration plan, backup/restore plan, and unnecessary-table warnings.
```
