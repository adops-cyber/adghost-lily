# Merged UI/UX skills — index + enforcement

These are the design skills merged into Lily, each distilled into a loadable rule file (real rules + attribution + install + how Lily uses it). Load the one(s) relevant to the task; the consolidated theory is in `../UNIFIED_DESIGN_SYSTEM.md` and the concrete component layer is in `../COMPONENT_SYSTEM.md`.

| Skill | File | What it gives Lily | Source |
|---|---|---|---|
| Impeccable | `impeccable.md` | Design laws + absolute bans + AI-slop test | github.com/pbakaus/impeccable |
| taste-skill | `taste-skill.md` | VARIANCE/MOTION/DENSITY dials + structure rules + brief→system map | github.com/Leonxlnx/taste-skill |
| UI/UX Pro Max | `ui-ux-pro-max.md` | Generate-system-from-brief + 67 styles/161 palettes/57 pairings + UX checks | github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| Awesome DESIGN.md | `awesome-design-md.md` | Drop-in brand `DESIGN.md` systems | github.com/VoltAgent/awesome-design-md |
| Stitch | `stitch.md` | Vibe/adjective design + `DESIGN.md` export | stitch.withgoogle.com |
| 21st.dev | `21st-dev.md` | Real shadcn/Radix component + block registry | 21st.dev |
| SkillUI | `skillui.md` | Reverse-engineer a real design system from URL/repo/dir | github.com/amaancoderx/npxskillui |
| WebGPU (Three.js TSL) | `webgpu-threejs-tsl.md` | GPU 3D / shader heroes + gating | github.com/dgreenheck/webgpu-claude-skill |
| Google Fonts | `google-fonts.md` | Font pairings + loading (no Inter/Roboto) | fonts.google.com |
| Playwright | `playwright-ui-testing.md` | Visual / responsive / a11y testing | github.com/microsoft/playwright |

## Depth & tokens (why these aren't full repo dumps)

Each file is the **operational rule set distilled from the source** — the actual tables, values, bans, commands, and code skeletons an agent needs to act (e.g. `taste-skill.md` carries the real dial-inference table + a verbatim GSAP skeleton; `impeccable.md` carries the laws + absolute bans + slop test). They are loaded **on demand, usually one at a time**, so per-file size is what matters, not the total — full-repo vendoring would blow the token budget and duplicate upstream licenses. When a task genuinely needs a source's complete verbatim docs, install the upstream skill with the command in its file and load it directly.

## How Lily uses these (by task)

- **Redesign / "match this site":** `skillui.md` (extract real tokens first) → build against the extracted `DESIGN.md` → Impeccable + taste-skill laws → Playwright test.
- **New UI / build:** UI/UX Pro Max generator → `DESIGN.md` (Awesome/Stitch as starting points) → 21st.dev/shadcn real components → Impeccable + taste-skill → Google Fonts → (3D only if needed) WebGPU → Playwright.
- **`audit ui`:** run the coverage matrix below; report plain-English (no internal rule names) per `SKILL.md` live-site contract.
- **`test ui/ux`:** Playwright.

## Audit-coverage matrix (every UI audit must cover all rows)

The audit answer must reflect a check of each — even when phrased in plain English to the user. If a row can't be checked from the available evidence, say so and offer the live test.

| Area | Checks (sources) |
|---|---|
| Design system | tokens exist + referenced by name; consistent radius/spacing scale (Pro Max, Stitch, SkillUI) |
| Color | OKLCH, tinted neutrals, committed strategy, no AI-purple/cyan-on-dark, contrast (Impeccable, Pro Max) |
| Typography | real fonts (no Inter/Roboto), display+body pairing, scale ≥1.25, 65–75ch (Impeccable, Google Fonts) |
| Surface depth | surface ladder, ONE cue per surface (border OR shadow), real internal hierarchy — not flat boxes (COMPONENT_SYSTEM) |
| Components | real/registry components, 8 states, no nested cards, no identical grids, no side-stripes/gradient-text (21st.dev, Impeccable) |
| Layout / structure | VARIANCE>4 ⇒ not centered, bento has no blank cells + variety, ≤2 zigzag, no decorative numbering (taste-skill) |
| Motion | motivated + shown if claimed, no layout-prop animation, reduced-motion, no scroll listener (taste-skill, Impeccable) |
| Copy / conversion | scannable, clarity>cleverness, results not features, real proof (no invented metrics), transparent pricing, niche, no em dashes (COMPONENT_SYSTEM §9, Impeccable) |
| Accessibility | contrast, focus-visible, ARIA, touch targets ≥44px (Pro Max, Playwright/axe) |
| Performance | <3s, optimized assets, lazy 3D, no first-paint block (COMPONENT_SYSTEM §9, WebGPU gating) |
| Responsive | 320/375/414/768/1280, no horizontal scroll (Playwright) |

## Enforcement
- **Build/redesign is not done** until the §7 pre-ship visual check passes and (when "test" is requested) Playwright ran with evidence.
- **Builds carry a one-line Design Decisions stamp** so the merge is visible: style · theme/palette · fonts · dials · depth model · component source. (Hallmark/taste-skill convention.)
- Owner/live-site audits stay plain-English (no rule names) per the `SKILL.md` `/lily audit ui <url>` contract; the matrix above is the internal coverage, not the output vocabulary.
