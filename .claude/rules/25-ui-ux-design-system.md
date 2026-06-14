# UI/UX Design System Router

Load only for design, UI implementation, motion, 3D, accessibility, or visual QA tasks.

Detailed references:
- references/ui-ux-design/COMPONENT_SYSTEM.md  (DESIGN.md-first, real components vs flat boxes, surface depth, recipes, taste dials, Playwright test §8)
- references/ui-ux-design/UNIFIED_DESIGN_SYSTEM.md  (41 anti-slop rules + motion)
- references/ui-ux-design/3D_MOTION_SYSTEM.md  (motion / WebGPU)
- .claude/rules/ui-ux/unified-design-system.md
- .claude/rules/ui-ux/3d-motion-system.md

Before emitting UI: DESIGN.md tokens first → real components (shadcn/21st.dev/Radix) → depth (border OR shadow) → 8 states → taste dials. Test ui/ux = drive with Playwright CLI, report evidence.

Do not load large design references for backend/API/database/security tasks.
