# PRO_UI_STANDARDS — Anti-Slop UI Cheat Sheet

<tldr>Dense DO/DON'T rules for non-slop UI. Mechanical rules are enforced by scripts/check-ui-slop.py (emojis-as-icons, pure #000/#FFF backgrounds, blur-less shadows, Inter/Roboto/Arial, transition:all, scale(0), hr/border-b dividers, stock images, nested same-radius all FAIL).</tldr>

> Cheat sheet. Strict one-liners, no prose. Mechanical violations block via scripts/check-ui-slop.py.

## 1. Vibe-Code
- DO use Lucide / Phosphor icons.
- DON'T use emojis as UI icons.
- DON'T repeat the same KPI twice.
- DO use kebab (three-dot) overflow menus.
- DO use modals for sparse forms.

## 2. Hierarchy / Type
- DO use a 4-point grid (8px base).
- DO tighten headers: -2% tracking, 110% line-height.
- DON'T ship more than 6 font sizes.
- DO separate blocks with ~32px whitespace.

## 3. Color
- DO follow the 60-30-10 split.
- DON'T use pure black (#000) or pure white (#FFF).
- DON'T color icons (status colors only).
- DO design dark mode intentionally (lighter cards, desaturated logos) — never just an inverted light theme.

## 4. States / Shadows
- DO build all 4 button states: default, hover (lighter), active (darker), disabled (desaturated).
- DON'T use harsh shadows — drop opacity, raise blur.
- DO match icon size to the font's line-height.

## 5. Landing Pages
- DON'T use stock images (no unsplash / pexels / placeholder).
- DO use real product screenshots.
- DO write copy about how it helps, not feature lists.
- DO use bento grids and progressive-blur marquees.
- DO use mega menus with image previews.

## 6. Playful
- DON'T ship sterile AI mush.
- DO add contextual doodles / twinkles.
- DO use entrance animation (rotate / pop / fly-in) + parallax.
- DO make the 404 page quirky.

## 7. Cheat Codes
- DO apply negative kerning (-2% to -4%) on text > 70px.
- DO fix nested corners: inner_radius = outer_radius - padding.
- DO use iOS-style corner smoothing.
- DON'T use <hr> for list separation.

## 8. Dashboards
- DO build the sidebar as a spine: profile top, settings bottom.
- DO use smaller fonts (headers max ~24px).
- DO separate tables with whitespace, not lines.
- DO use popovers (non-blocking) over modals (blocking).
- DO implement optimistic UI.

## 9. Color Engineering
- DO build HSB palettes: saturation +20, brightness -10 per step.
- DO map to Tailwind values (light: 50/500, dark: 300/950).
- DO create dark-mode depth: brightness +4-6, saturation -10-20 per layer.

## 10. SaaS Layouts
- DO use clickable multisections (tabbed features).
- DO use "Simple Bento" grids.
- DO keep straight-line grids.
- DO add subtle background gradients to heroes.

## 11. Genius UX
- DO start from user intent before building UI.
- DO design for worst-case content: truncate long names, contrast circle behind icons.
- DO use progressive disclosure ("Load More" over infinite scroll).
- DON'T use scroll-jacking.

## 12. 10x Visuals
- DO pick an "Anchor Font" for headlines first (sets brand personality).
- DO pick a "Star of the Show" visual tied to the brand seed.
- DO use "Visual Rhyming": repeat brand shapes (e.g. triangles) in buttons/masks.
- DO use opacity for hierarchy: 100% headers, 70% subheaders.

## 13. Brutally Honest
- DO nail the 4 pillars: layout, color, type, images.
- DO nail the hero — 85% never scroll past it.
- DO write good copy; words close deals.
- DO justify each design decision (prevents arbitrary changes).
- DON'T force originality — borrow and spin.

## 14. Design Styles (classify in DESIGN.md)
- DO tag the project vibe as exactly one anchor:
- Steve Jobs — skinny sans, organized. | Jensen Huang — precise, calculated, tech.
- Drew Barrymore — warm, candid. | Zendaya — ultra-minimal, trendsetting.
- Virgil Abloh — unignorable, distinct. | Christopher Nolan — cinematic, immersive.
