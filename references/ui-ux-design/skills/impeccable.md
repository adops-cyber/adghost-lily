# Impeccable — design laws (merged into Lily)

Source: https://github.com/pbakaus/impeccable (Apache-2.0; based on Anthropic's frontend-design skill). Distilled here; full anti-pattern detector set lives in `../UNIFIED_DESIGN_SYSTEM.md`.

**When Lily uses it:** every design build, redesign, and `audit ui` — these are the non-negotiable laws an interface must pass.

## Shared design laws
- **Color — OKLCH.** Reduce chroma near L 0/100. Never `#000`/`#fff`; tint every neutral toward the brand hue. Pick a strategy first: Restrained (neutrals + 1 accent ≤10%) · Committed (1 color 30–60%) · Full-palette (3–4 roles) · Drenched (surface IS the color). Don't reflexively collapse to Restrained.
- **Theme by scene, not default.** Write one sentence of the physical scene (who/where/light/mood); if it doesn't force light vs dark, add detail until it does. "Dark because tools look cool" is banned.
- **Typography.** Body measure 65–75ch. Hierarchy via scale + weight, ≥1.25 ratio between steps. No flat scales.
- **Layout.** Vary spacing for rhythm (same padding everywhere = monotony). Cards are the lazy answer — use only when truly the best affordance; **nested cards are always wrong**; don't wrap everything in a container.
- **Motion.** Don't animate layout properties. Ease-out with exponential curves (quart/quint/expo). No bounce, no elastic.
- **Copy.** Every word earns its place; no restated headings. **No em dashes** (and not `--`).

## Absolute bans (match-and-refuse — rewrite the element)
- Side-stripe borders (colored `border-left/right` > 1px on cards/alerts/lists).
- Gradient text (`background-clip:text` + gradient). Use one solid color; emphasis via weight/size.
- Glassmorphism as default (blur/glass for decoration).
- The hero-metric template (big number + small label + gradient accent).
- Identical card grids (same-size icon + heading + text, repeated).
- Modal as first thought (exhaust inline / progressive disclosure first).

## The AI-slop test (run before shipping)
If someone could say "AI made that" without doubt, it failed. Two altitudes:
- **First-order:** can the theme+palette be guessed from the category alone? (observability→dark blue, finance→navy+gold, crypto→neon-on-black) → rework the scene + color strategy.
- **Second-order:** can the aesthetic be guessed from category + anti-reference? (AI tool that's "not SaaS" → editorial-typographic) → rework until neither is obvious.
