# Component & Visual System — make real, non-flat UI (not just spacing/text)

<tldr>This is the missing layer between "good spacing/typography" (already in UNIFIEDDESIGNSYSTEM.md) and actual visual components — cards with depth, real buttons/inputs/tables/modals, surface layering,...</tldr>

This is the missing layer between "good spacing/typography" (already in `UNIFIED_DESIGN_SYSTEM.md`) and **actual visual components** — cards with depth, real buttons/inputs/tables/modals, surface layering, and where to get production components instead of hand-rolling flat boxes.

Read this for any real UI build/redesign. Pair it with `UNIFIED_DESIGN_SYSTEM.md` (41 anti-slop rules + motion) and `3D_MOTION_SYSTEM.md` (motion/3D).

Sources distilled: **Impeccable** + **Hallmark** (anti-slop laws + 41 detectors, already merged in `UNIFIED_DESIGN_SYSTEM.md`), **taste-skill** (VARIANCE/MOTION/DENSITY dials + structure rules + GSAP), **UI/UX Pro Max** (design-system generator + UI-style/palette/font intelligence + a11y rules), Google Stitch `DESIGN.md`, VoltAgent `awesome-design-md`, 21st.dev / shadcn/ui / Radix, **WebGPU/Three.js** (advanced 3D), Google Fonts. Defensive/honest: never invent metrics, logos, or fonts a project doesn't have.

---

## 0. Why AI UI looks flat (the actual failure)

Flat output happens when the agent invents one-off `<div>`s with padding and text but no **design system** and no **depth model**. Fix the root cause in this order:

1. **Establish a `DESIGN.md` first** (tokens + component patterns) — §1. This is the convergent standard (Stitch, awesome-design-md, Impeccable all use it).
2. **Pull real components from a registry** instead of hand-rolling — §2.
3. **Apply a surface + elevation model** so things have depth — §3.
4. **Use the component recipes** (card/button/input/etc.) with all 8 states — §4.
5. **Pick real fonts + a color strategy** — §5.

---

## 1. DESIGN.md first (the project's locked design system)

Before generating UI, create or read `DESIGN.md` at the project root. It is plain markdown the agent reads on every UI task so output stays consistent instead of re-improvised. If one exists, it overrides defaults; if not, create it from the brief (or adapt a ready-made one from VoltAgent `awesome-design-md` — 60+ real brand systems: Stripe, Linear, Vercel, Supabase, Notion).

Minimum `DESIGN.md` (fill every value; tokens are referenced by name in code, never inlined):

```md
# DESIGN.md

## Brand & register
- Register: brand (design IS the product) | product (design SERVES it)
- Vibe (3 adjectives, an extreme tone): e.g. editorial · warm · precise
- Theme + scene: light/dark chosen from a one-sentence physical scene, not a default
- (brand register only) Audience + niche · ideal client · single primary action · the RESULT sold (leads/sales/authority) · proof/metrics that are REAL — applies §9 conversion principles

## Color (OKLCH; tint neutrals toward brand hue; never #000/#fff)
- --bg / --surface-1 / --surface-2 / --surface-3 (layered, ascending lightness or elevation)
- --text / --text-muted (ink at 60–70%, not gray-on-color)
- --border (1px hairline, tinted)
- --accent (one role for Restrained; 30–60% for Committed)
- --accent-fg, --success, --warning, --danger
- Color strategy: Restrained | Committed | Full-palette | Drenched

## Type (no Inter/Roboto/Arial; pair display + body)
- --font-display / --font-body / --font-mono
- Scale: 1.25+ ratio between steps; body measure 65–75ch

## Space & shape
- --space-* (4pt scale); --radius-sm/md/lg/full
- --shadow-1/2/3 (elevation; see §3) — pick border OR shadow per surface, not both

## Motion
- --ease-out (cubic-bezier(0.23,1,0.32,1)); --dur-fast 150ms / --dur 250ms
- Reduced-motion: collapse to ≤150ms opacity

## Components in use
- Source registry (e.g. shadcn/ui + 21st.dev), variants, states required (8)
```

> Tip: Google **Stitch** (stitch.withgoogle.com) can generate a visual system + export a `DESIGN.md`; you can also drop one from `awesome-design-md` and edit it. Either way the agent treats `DESIGN.md` as the source of truth.

### 1b. Generate the system from the brief first (UI/UX Pro Max workflow)

Don't pick colors/fonts ad hoc mid-build. **Before writing any UI code, derive the system from the product** (the UI/UX Pro Max "Design System Generator" idea):

1. **Classify the product** → industry/category (SaaS, fintech, healthcare, e-commerce, dev-tool, luxury, AI-native…). The category drives palette mood, density, and trust patterns.
2. **Pick a named UI style** (commit to one): Minimalism · Editorial · Neumorphism · Glassmorphism (sparingly) · Brutalism · Aurora/atmospheric · AI-native · Soft-UI · Luxury-serif. The style fixes radius/shadow/surface language so it isn't improvised.
3. **Pick palette + type from the style + industry**, not vibes — record into `DESIGN.md` tokens. Industry-appropriate color mood + a display/body pairing (see §5).
4. **Pick the landing/app macrostructure** (hero type, sections) and the **UX rules** that apply (loading/empty/error, touch targets, focus, contrast).

Output of steps 1-4 IS the `DESIGN.md`. Only then build components (§2-§4).

**If it's a website/landing (brand register), apply §9's 15 conversion principles here** — they shape structure (scannable, fewer pages, clear primary action), copy (results not features, ruthlessly cut), imagery (real not stock), and pricing (transparent). If the user's brief contradicts them (hide pricing, "for everyone", stock photos, a flashy 3D hero), push back and explain before building.

---

## 2. Get real components — don't hand-roll flat ones

The single biggest quality jump: install polished, accessible components and restyle them to the `DESIGN.md`, instead of generating bespoke flat markup. Pick the source by brief (taste-skill's brief→system map). **Install the official package; never recreate its CSS by hand or import tokens then override 90%.**

| Brief | Use | Get it |
|---|---|---|
| Modern SaaS / indie, you own the code | **shadcn/ui** + **21st.dev** | `npx shadcn@latest add button card dialog` · community blocks: `npx shadcn@latest add "https://21st.dev/r/<author>/<component>"` |
| Need a hero/pricing/testimonial **block** | **21st.dev** marketing blocks | search 21st.dev → install via shadcn CLI |
| Accessible unstyled primitives | **Radix UI** / `@radix-ui/themes` | `npm i @radix-ui/themes` |
| Google-ish product | **Material 3** tokens | official MUI/Material packages |
| Enterprise / data-dense analytics | **Carbon** (`@carbon/*`) | official |
| Shopify admin | **Polaris** | official |
| Atlassian/Jira-style | `@atlaskit/*` | official |
| GitHub-style devtool | **Primer** (`@primer/*`) | official |
| Gov / trust-first | `govuk-frontend` / `uswds` | official |

Rules: restyle via tokens (the `DESIGN.md` variables), keep the library's accessibility + state handling, never ship a component in its default unstyled look, never nest cards, never emit identical icon+heading+text card grids (Impeccable bans).

---

## 3. Surface & elevation model (this is what kills "flat")

Depth comes from a deliberate surface ladder + one depth cue per surface. Don't combine a 1px border AND a wide shadow on the same element (Impeccable rule 23 — pick one).

- **Surface ladder:** `--bg` (page) → `--surface-1` (card) → `--surface-2` (raised/popover) → `--surface-3` (modal/menu). Each step ~3–6% lighter (dark themes) or a hair darker/tinted (light themes), or separated by elevation.
- **Two valid depth languages — pick one per surface:**
  - *Soft elevation* (light themes, product UI): layered shadow, no border.
    ```css
    --shadow-1: 0 1px 2px oklch(0% 0 0 / .06), 0 1px 3px oklch(0% 0 0 / .10);
    --shadow-2: 0 4px 8px oklch(0% 0 0 / .08), 0 8px 24px oklch(0% 0 0 / .10);
    --shadow-3: 0 12px 24px oklch(0% 0 0 / .12), 0 24px 64px oklch(0% 0 0 / .14);
    ```
  - *Hairline + tint* (dark themes, editorial): 1px tinted border on a tinted surface, no shadow.
    ```css
    .card { background: var(--surface-1); border: 1px solid var(--border); border-radius: var(--radius-lg); }
    ```
- **Internal hierarchy** is what makes a card feel designed: a clear lead element (title/figure/number), supporting text at `--text-muted`, generous internal padding (`--space-lg`), and one accent touch — not four equal lines of gray text.
- **Radius consistency:** one radius family. Nested radii: inner = outer − padding. Don't mix 4px and 24px arbitrarily.

---

## 4. Component recipes (real anatomy, all 8 states)

Every interactive component ships **8 states**: default · hover · `:focus-visible` · `:active` · disabled · loading · error · success. Animate `transform`/`opacity` only; `:focus-visible` ring shows instantly at ≥3:1 contrast.

- **Card.** Surface (one depth cue, §3) + radius + internal padding. Variants: *elevated* (shadow), *outlined* (border), *interactive* (hover lifts: `transform: translateY(-2px)` + shadow step up), *media* (image uses `aspect-ratio` + `object-fit: cover`, content below). Anatomy: optional media → lead (title/metric) → body (`--text-muted`) → actions. Never nest cards; vary sizes in a grid (avoid identical grids).
- **Button.** Variants: *primary* (accent bg, `--accent-fg`), *secondary* (surface + border), *ghost* (text only), *destructive* (danger). States: hover = surface/lightness shift; active = `translateY(1px)`; disabled = reduced opacity + `cursor: not-allowed`; loading = spinner + keep width (no layout shift); never animate keyboard-triggered actions.
- **Input / field.** Label (always, not just placeholder) → control → help/error line. Focus ring on the control; error state sets `--danger` border + message; success sets `--success`. 44px min touch target on mobile.
- **Badge / chip.** Tinted background (accent/state at low chroma) + readable fg; not a side-stripe.
- **Table.** Sticky header, zebra via `--surface-1`/bg (subtle), right-align numerics, row hover, empty/loading/error states, horizontal scroll wrapper on mobile (`overflow:auto`).
- **Modal / dialog.** Use a real primitive (Radix/shadcn) for focus trap + escape + scrim. `--surface-3`, `--shadow-3`, enter with ease-out ≤250ms. Modals are often laziness — prefer inline/progressive disclosure first (Impeccable).
- **Empty / loading / error / success** states are required for any data surface — design them, don't leave blank.

---

## 5. Fonts & color strategy (quick, opinionated)

- **Fonts (Google Fonts):** never Inter/Roboto/Arial/system-ui-alone. Pair a display + body:
  - Modern SaaS: **Geist** + Geist Mono · **Space Grotesk** + Inter Tight · **Plus Jakarta Sans** + DM Sans
  - Editorial / brand: **Newsreader** or **Source Serif 4** (display) + a clean sans body · **Cormorant** for luxury display
  - Technical/terminal: a real mono (e.g. JetBrains Mono) only when the aesthetic is the point
  - Load 2 weights per face max; cap display tracking at −0.02em.
- **Color strategy (pick one, commit):** Restrained (tinted neutrals + 1 accent ≤10%) · Committed (1 saturated color 30–60%) · Full-palette (3–4 named roles) · Drenched (surface IS the color). Don't reflexively collapse everything to Restrained, and don't reach for purple→blue / cyan-on-dark (AI tells).

---

## 6. Taste dials + structure rules (taste-skill)

Set three dials from the brief and let them drive layout decisions (so output isn't a centered template):

- **DESIGN_VARIANCE (1-10)** — symmetry → artsy. When **>4, anti-center bias**: no centered hero/H1; use split-screen, left-content/right-asset, asymmetric whitespace, or scroll-pinned structure.
- **MOTION_INTENSITY (1-10)** — *"motion claimed = motion shown"*: if >4 the page must actually move (hero entry, scroll-reveal, hover physics); if you can't ship working motion, drop the dial to 3 and ship clean static. Every animation must be **motivated** (hierarchy/storytelling/feedback/state), never "looked cool". Never half-build motion (cut-off ScrollTriggers, missing cleanups).
- **VISUAL_DENSITY (1-10)** — airy → packed. At >7, generic card containers are banned; metrics breathe in plain layout.

Structure rules (enforced):
- **Bento cell-count:** a bento grid has exactly as many cells as content — never an empty/blank tile. **Bento background diversity:** ≥2-3 cells need real variation (image, brand gradient — not AI-purple, pattern, tint), not white-on-white text cards.
- **Zigzag cap:** max 2 consecutive image+text-split sections; the 3rd is a fail — break with full-width/stack/bento/marquee.
- **Scroll:** `window.addEventListener("scroll", …)` is banned (jank). Use IntersectionObserver, CSS `animation-timeline: view()`, Motion `useScroll()`/`whileInView`, or GSAP `ScrollTrigger` (isolated leaf component + `useEffect` cleanup). Prefer `whileInView` for simple "appear on enter".
- **Zero em dashes** anywhere (headlines, body, alt text); use a regular hyphen.

## 6b. 3D / GPU heroes (WebGPU / Three.js)

For ambitious GPU-accelerated 3D, particles, or shader heroes, reach for **WebGPU** (with a WebGL/Three.js fallback) — see `3D_MOTION_SYSTEM.md` for the motion craft. Rules: only when the hero genuinely needs it (never decoration); lazy-load and gate behind `prefers-reduced-motion` + a perf/FPS budget; provide a static poster fallback; isolate in a leaf component with proper teardown. Don't ship a heavy 3D scene that blocks first paint or tanks mobile.

---

## 7. Pre-ship visual check (run before "done")

- [ ] `DESIGN.md` exists and code references tokens by name (no inline hex/oklch, no `font-family:"X"` bypass).
- [ ] Components come from a real registry or are restyled primitives — not bespoke flat boxes.
- [ ] Every surface has exactly one depth cue (border OR shadow), consistent radius family.
- [ ] Every interactive element has all 8 states; `:focus-visible` visible at ≥3:1.
- [ ] Real fonts (no Inter/Roboto), committed color strategy, no purple→blue/cyan-on-dark.
- [ ] No nested cards, no identical icon+heading+text grids, no side-stripe borders, no gradient text.
- [ ] Empty/loading/error/success designed; mobile verified at 320/375/414/768px, no horizontal scroll.
- [ ] Dials honored: VARIANCE>4 ⇒ not centered; MOTION>4 ⇒ motion actually ships and is motivated; DENSITY tuned. Bento has no blank cells + has visual variety; ≤2 consecutive zigzag sections.
- [ ] No invented metrics/logos/testimonials; copy is specific and human (no em dashes, no buzzwords).
- [ ] If asked to "test ui/ux": Playwright actually ran (§8) — breakpoint screenshots taken, console clean, axe passed — result stated with evidence.

Then run the deeper anti-slop gates in `UNIFIED_DESIGN_SYSTEM.md`.

---

## 8. Test the UI/UX with Playwright (when the user says "test ui/ux")

Don't eyeball-claim "it works" — drive the real page with the **Playwright CLI** and report evidence. Use this whenever the user says *test ui*, *test ux*, *check the UI*, *visual test*, *responsive test*, or *a11y test*.

Setup (once): `npm i -D @playwright/test && npx playwright install` (add `@axe-core/playwright` for accessibility).

Core moves:
- **Screenshot at real breakpoints** to prove responsive + catch flat/broken layout: 320 / 375 / 414 / 768 / 1280 px.
  ```bash
  npx playwright screenshot --viewport-size=375,812 http://localhost:3000 mobile.png
  npx playwright screenshot --viewport-size=1280,800 http://localhost:3000 desktop.png
  ```
- **Assert UX invariants** in a spec (`tests/ui.spec.ts`), run `npx playwright test`:
  - No horizontal scroll: `scrollWidth <= clientWidth` at each width.
  - No console errors / failed requests (listen to `page.on('console')` + `page.on('requestfailed')`).
  - Focus-visible ring present on tab; clickable targets ≥ 44px on mobile.
  - Key flows reachable (nav, primary CTA, form submit).
  - **Accessibility:** run axe — `expect((await new AxeBuilder({page}).analyze()).violations).toEqual([])`.
- **Capture interactions:** `npx playwright codegen http://localhost:3000` to record a flow; `npx playwright test --ui` for the interactive runner; `--trace on` for a trace to inspect.

Report back: attach/inspect the breakpoint screenshots, list any console errors, axe violations, and overflow failures, then fix and re-run. "Tested" means Playwright ran and you state the result — not an assertion without evidence (mirrors the Lily Result Structure Proof rule).

---

## 9. Website / landing principles (brand register) — apply at project start, enforce, push back

For any marketing site / landing page / portfolio (the **brand** register), these 15 conversion + credibility principles are reality, not opinion. Capture the relevant ones into `DESIGN.md` **at project start** (§1), build to them, and check them at handoff. **When the user asks for something that violates one, say so, explain the cost in leads/trust, and propose the fix before building** — don't silently comply.

| # | Principle | Build to it | Flag + push back when… |
|---|---|---|---|
| 1 | **Design for scanners** | Short punchy paragraphs, bold key info, strong F/Z hierarchy; critical points impossible to miss | walls of text, no visual hierarchy |
| 2 | **Halo effect / first impression** | Polished, current, intentional (opinion formed in <0.5s) | cheap/dated/templated look that taints perceived quality |
| 3 | **No generic stock imagery** | Real team/office photos; authenticity is the trust signal in the AI era | stock boardroom shots or AI images passed off as real |
| 4 | **Clarity over cleverness** | What you do + how to buy obvious in seconds | clever hero with no clear value prop or action |
| 5 | **Ruthless copy editing** | Cut copy in half, then again; every sentence earns its place | essay-length copy, restated headings |
| 6 | **Transparent pricing** | Show pricing; it filters wrong leads, attracts right ones | hidden "contact us" pricing with no real reason |
| 7 | **Differentiate** | Show unique process, personality, POV | looks identical to competitors → commodity, price-only competition |
| 8 | **Speed** | <3s load; optimize for mobile + poor connections; compress images, cut bloat | heavy/unoptimized assets, plugin bloat, desktop-only testing |
| 9 | **Functional animation only** | Hover feedback, natural fade-in; motion must be motivated (ties to MOTION dial §6) | decorative 3D/parallax showmanship that distracts or slows load |
| 10 | **Design for the customer, not yourself** | Let click/drop-off data guide choices; solve their problem | choices driven by owner taste / internal brand ego |
| 11 | **Fewer, high-impact pages** | Consolidate; each page is a hurdle/decision | page sprawl (a dozen mediocre pages) |
| 12 | **Transform the About page** | Credibility via metrics (revenue, clients served) + the transformation you deliver | resume/"founded in 1998" dry history |
| 13 | **Repel to resonate** | Name the niche + ideal client; filter bad fits | "for everyone" positioning |
| 14 | **Launch is the start** | Treat as living tool: data, A/B, CRO after go-live | one-and-done build mindset |
| 15 | **Sell results, not features** | End-states: leads, sales, authority, time saved | feature lists with no outcome |

These sit **on top of** the anti-slop rules (§6, `UNIFIED_DESIGN_SYSTEM.md`): no AI-purple gradients, no Inter/Roboto, no identical card grids, no invented metrics (principle 12's numbers must be real or honestly placeholdered). Principle 9 reconciles with WebGPU/3D (§6b): 3D is allowed only when it genuinely serves the message and stays within the perf budget — never "to show design prowess."

**Brand-register pre-ship add (run with §7):** scanner hierarchy present · clear value prop + primary action above the fold · real imagery (no stock/AI-as-real) · pricing transparent or justified · copy ruthlessly cut · differentiated look · <3s on mobile · animation functional only · pages consolidated · About proves transformation · niche stated · results-led copy.
