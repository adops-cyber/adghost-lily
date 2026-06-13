# Example TRD — Invoice Tracker

## Technical Overview
- Architecture: modular monolith
- Frontend: React/Vite or Next.js depending on SEO needs
- Backend: Node/Fastify or NestJS
- Database: PostgreSQL
- Queue: Redis/BullMQ for emails and reminders

## ADR — Architecture Style
- Context: Small team, MVP, clear but evolving domain.
- Decision: Modular monolith.
- Alternatives: Microservices rejected due operational overhead.
- Consequences: Faster development, easier local testing, later extraction possible.
