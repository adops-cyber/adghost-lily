# UI/UX Pro Max — design intelligence + generator (merged into Lily)

Source: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill. Install upstream: `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` then `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill` (or `npx -y skills add nextlevelbuilder/ui-ux-pro-max-skill --skill ui-ux-pro-max`). MCP: `npx -y @nextlevelbuilder/ui-ux-pro-max-mcp`.

**When Lily uses it:** at project start (generate the system from the brief before any UI code) and in `audit ui` (the UX-guideline checks).

## The core idea: generate the system from the brief FIRST
It packages a searchable design knowledge base — **67 UI styles, 161 industry color palettes, 57 font pairings, 99 UX guidelines, 25 chart types, 16 tech stacks, 161 reasoning rules**. Before generating UI you query it and produce a tailored design system (the `DESIGN.md`).

Workflow (the "Design System Generator"):
1. **Classify the product** → industry/category (SaaS, fintech, healthcare, e-commerce, dev-tool, luxury…). Category drives palette mood, density, trust patterns.
2. **Pick a named UI style** (commit): Minimalism · Glassmorphism (sparingly) · Neumorphism · Brutalism · Aurora/atmospheric · AI-Native · Soft-UI · Luxury-serif. Style fixes radius/shadow/surface language.
3. **Pick palette + typography** from style + industry (Primary/Secondary/CTA/Background/Text/Border + display/body pairing).
4. **Pick landing/app macrostructure** (hero type + sections) and the **UX guidelines** that apply.
5. **Pick the tech stack rules** (React/Next, SwiftUI, Flutter…). Output of 1–5 IS the `DESIGN.md`.

## UX guidelines it enforces (use in audit + build)
- All interactive elements have hover + active states + smooth transitions.
- Loading / empty / error / success states present.
- Responsive breakpoints correct; touch targets ≥ 44px.
- Accessibility: contrast ratios, focus states, ARIA labels.
- z-index discipline; animation guidelines (no gratuitous motion).
- Charts: pick the right type + library (Chart.js/Recharts/D3) with accessibility notes.

## Enforcement snippet (rules the agent must follow when building UI)
- BEFORE generating UI code, derive the design system (steps above).
- Default Tailwind + a 4px/8px grid.
- Every interactive element MUST have hover/active states + transitions.
- Prefer Lucide for icons.
