# 21st.dev — real component registry (merged into Lily)

Source: https://21st.dev/home · https://github.com/serafimcloud/21st. The largest community registry of shadcn/ui-based React + Tailwind + Radix components, blocks, and hooks. shadcn-compatible: install straight into the project as code you own.

**When Lily uses it:** whenever a build needs a real, polished component or marketing block — install + restyle to the project's `DESIGN.md` instead of hand-rolling flat boxes.

## Install (don't copy-paste — use the CLI so deps come too)
```bash
# shadcn core primitives
npx shadcn@latest add button card dialog input table
# a specific community component / block from 21st.dev
npx shadcn@latest add "https://21st.dev/r/<author>/<component-name>"
```

## What's there
- **Marketing blocks:** heroes, features, testimonials, pricing, footers, CTAs.
- **UI components:** buttons, inputs, cards, modals, tables, forms, and more.
- Each has a live preview + full source; TypeScript-first; built on Tailwind + Radix primitives (accessible).

## Rules when using it
- Restyle via the project's tokens (the `DESIGN.md` variables) — never ship a component in its default look.
- Keep the library's accessibility + state handling (focus, ARIA, keyboard).
- Don't nest cards; vary card sizes in a grid (no identical icon+heading+text grids).
- Prefer official systems (Material/Carbon/Polaris/Primer/Radix Themes) when the brief matches one — see `taste-skill.md` map.
