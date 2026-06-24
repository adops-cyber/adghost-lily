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
- DO design dark mode intentionally — never an inverted light theme.

## 4. States / Shadows
- DO build all 4 button states (default, hover, active, disabled).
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
- DO apply negative kerning (-4%) on text > 70px.
- DO fix nested corners: inner radius = outer radius - gap.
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
- DO create dark-mode depth: brightness +4-6 per layer.

## 10. SaaS Layouts
- DO use clickable multisections (tabbed features).
- DO use "Simple Bento" grids.
- DO keep straight-line grids.
- DO add subtle background gradients to heroes.
