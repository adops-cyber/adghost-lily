# 🎨 Unified UI/UX Design System v2.0

<tldr>These are ABSOLUTE BANS. AI must never emit these patterns.</tldr>

> **A comprehensive design engineering skill that merges Emil Kowalski's animation craft, Hallmark's anti-slop structural discipline, and Impeccable's 41 deterministic detector rules into one unified system.**

## Sources Merged

| Source | Strength | What We Keep |
|--------|----------|-------------|
| **Emil Kowalski** | Animation physics, micro-interactions, performance | Spring physics, easing mastery, clip-path, transform rules, gesture handling |
| **Hallmark** | Anti-slop structural variety, macrostructures, theme system | 21 macrostructures, 22 themes, diversification rules, 8-state discipline |
| **Impeccable** | 41 deterministic anti-pattern detectors, brand/product modes | Anti-pattern rules, OKLCH color system, tinted neutrals, CLI detection |

---

## Part 1: Anti-Slop Foundation (From Impeccable + Hallmark)

### The 41 Anti-Pattern Rules (Deterministic Detectors)

These are **ABSOLUTE BANS**. AI must never emit these patterns.

#### Typography Anti-Patterns (Rules 1-8)

| # | Rule | Why Banned | Fix |
|---|------|-----------|-----|
| 1 | `font-family: Inter` | Most overused AI font | Pick from: Geist, Source Serif 4, Newsreader, Cormorant, Space Grotesk, DM Sans, Satoshi, Plus Jakarta Sans |
| 2 | `font-family: Roboto` | Google's default, overused | Same as above |
| 3 | `font-family: Arial` | System default, no character | Same as above |
| 4 | `font-family: system-ui` (alone) | Lazy fallback | Pair with a real display font |
| 5 | Monospace for "developer vibes" | Cliché | Use monospace only for actual code blocks |
| 6 | Large rounded icon above every heading | AI template tell | Remove or replace with meaningful imagery |
| 7 | `text-transform: uppercase` for body | Hard to read | Reserve for tiny labels only |
| 8 | Extreme negative letter-spacing | GPT tell | Keep tracking natural (-0.02em max for display) |

#### Color Anti-Patterns (Rules 9-18)

| # | Rule | Why Banned | Fix |
|---|------|-----------|-----|
| 9 | Gray text on colored backgrounds | Poor contrast, AI default | Use darker shade of background color |
| 10 | Purple-to-blue gradients | #1 AI slop tell | Use OKLCH palette with intentional hue |
| 11 | Cyan-on-dark palette | AI tool aesthetic | Pick a real brand color |
| 12 | Pure black `#000` | Harsh, unnatural | Use tinted neutral: `oklch(15% 0.02 280)` |
| 13 | Pure white `#fff` | Harsh on eyes | Use tinted paper: `oklch(98% 0.01 80)` |
| 14 | Neon on dark (unintentional) | Dated cyberpunk | Use atmospheric tones |
| 15 | Cream/beige "Claude beige" backgrounds | 74% GPT tell | Use intentional warm or cool neutral |
| 16 | AI color palette (cyan/purple/blue) | Template default | Build from seed color |
| 17 | Gray text `#6b7280` on white | Weak hierarchy | Use ink color at 60-70% opacity |
| 18 | Gradient text without purpose | Decorative noise | Use only for intentional emphasis |

#### Layout Anti-Patterns (Rules 19-28)

| # | Rule | Why Banned | Fix |
|---|------|-----------|-----|
| 19 | Everything centered | AI default | Prefer left-aligned with asymmetric balance |
| 20 | Cards nested inside cards | Visual noise | Flatten hierarchy |
| 21 | Identical card grids (icon + heading + text) | Template tell | Vary card sizes, content, or layout |
| 22 | Side-tab borders (left colored stripe) | AI component tell | Use subtle background or shadow instead |
| 23 | Thin border + wide shadow combo | GPT tell | Pick one: border OR shadow |
| 24 | Repeating stripes gradient | Decorative slop | Use solid or subtle texture |
| 25 | Image hover transform (scale) on all images | Performance + slop | Use only on interactive elements |
| 26 | Body text touching viewport edge | No margin | Add `padding-inline: var(--space-md)` |
| 27 | Clipped overflow containers | Broken UX | Use `overflow: auto` with intent |
| 28 | Numbered section markers (01, 02, 03) | Template editorial | Use only for genuinely ordinal content |

#### Motion Anti-Patterns (Rules 29-35)

| # | Rule | Why Banned | Fix |
|---|------|-----------|-----|
| 29 | `transition: all` | Performance killer | Specify exact properties |
| 30 | Bounce/elastic easing on UI | Feels dated, unprofessional | Use `cubic-bezier(0.23, 1, 0.32, 1)` |
| 31 | Animating width/height/padding | Layout thrashing | Animate `transform` and `opacity` only |
| 32 | Ease-in on dropdowns/modals | Feels sluggish | Use `ease-out` for entrances |
| 33 | Duration > 300ms on UI elements | Feels slow | Cap at 250ms for UI, 500ms for modals |
| 34 | Animation on keyboard shortcuts | Used 100+ times/day | No animation. Ever. |
| 35 | No `prefers-reduced-motion` support | Accessibility violation | Wrap all motion in media query |

#### Content Anti-Patterns (Rules 36-41)

| # | Rule | Why Banned | Fix |
|---|------|-----------|-----|
| 36 | Marketing buzzwords ("boost productivity") | Empty, slop | Use specific, honest copy |
| 37 | Invented metrics ("+47% conversion") | Fake social proof | Use real data or placeholder |
| 38 | Em-dash overuse | Pretentious | Use commas or periods |
| 39 | Aphoristic cadence ("Build faster. Ship smarter.") | AI copy tell | Write like a human |
| 40 | Theater slop phrases | Cliché | Be specific |
| 41 | Oversized H1 (> 9rem without justification) | Breaks layout | Size by content length (see below) |

---

## Part 2: Animation Engineering (From Emil Kowalski)

### The Animation Decision Framework

Before writing ANY animation code, answer these questions:

#### 1. Should this animate at all?

| Frequency | Decision |
|-----------|----------|
| 100+ times/day (keyboard, command palette) | **NO animation. Ever.** |
| Tens of times/day (hover, list nav) | Remove or drastically reduce |
| Occasional (modals, drawers, toasts) | Standard animation |
| Rare/first-time (onboarding, celebrations) | Can add delight |

**Never animate keyboard-initiated actions.** Raycast has zero open/close animation. That is optimal.

#### 2. What is the purpose?

Valid purposes only:
- **Spatial consistency**: Toast enters/exits same direction
- **State indication**: Morphing feedback button
- **Explanation**: Marketing animation showing how feature works
- **Feedback**: Button scales on press
- **Prevent jarring changes**: Elements appearing without transition feel broken

If purpose is just "it looks cool" and user sees it often → **Don't animate.**

#### 3. What easing should it use?

```
Is element entering or exiting?
  Yes → ease-out (starts fast, feels responsive)
  No →
    Is it moving/morphing on screen?
      Yes → ease-in-out (natural acceleration/deceleration)
    Is it hover/color change?
      Yes → ease
    Is it constant motion (marquee, progress)?
      Yes → linear
    Default → ease-out
```

**Critical: Use custom easing curves.** Built-in CSS easings are too weak.

```css
:root {
  /* Strong ease-out for UI interactions */
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);

  /* Strong ease-in-out for on-screen movement */
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);

  /* iOS-like drawer curve */
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);

  /* Spring-like (no bounce) */
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
}
```

**Never use `ease-in` for UI animations.** It starts slow, making the interface feel sluggish.

#### 4. How fast should it be?

| Element | Duration |
|---------|----------|
| Button press feedback | 100-160ms |
| Tooltips, small popovers | 125-200ms |
| Dropdowns, selects | 150-250ms |
| Modals, drawers | 200-500ms |
| Marketing/explanatory | Can be longer |

**Rule: UI animations stay under 300ms.**

### Spring Animations

Use springs for:
- Drag interactions with momentum
- Elements that should feel "alive" (Apple Dynamic Island style)
- Gestures that can be interrupted mid-animation
- Decorative mouse-tracking

```jsx
// Without spring: feels artificial
const rotation = mouseX * 0.1;

// With spring: feels natural, has momentum
const springRotation = useSpring(mouseX * 0.1, {
  stiffness: 100,
  damping: 10,
});
```

**Apple's recommended spring config:**
```js
{ type: "spring", duration: 0.5, bounce: 0.2 }
```

**Traditional physics:**
```js
{ type: "spring", mass: 1, stiffness: 100, damping: 10 }
```

Keep bounce subtle (0.1-0.3). Avoid bounce in most UI contexts.

### Component Animation Rules

#### Buttons Must Feel Responsive
```css
.button {
  transition: transform 160ms var(--ease-out);
}
.button:active {
  transform: scale(0.97);
}
```

#### Never Animate from scale(0)
```css
/* BAD */
.entering { transform: scale(0); }

/* GOOD */
.entering {
  transform: scale(0.95);
  opacity: 0;
}
```

#### Popovers: Origin-Aware Scaling
```css
/* Popovers scale from trigger */
.popover {
  transform-origin: var(--radix-popover-content-transform-origin);
}

/* Modals stay centered */
.modal {
  transform-origin: center;
}
```

#### Tooltips: Skip Delay on Subsequent Hovers
```css
.tooltip {
  transition: transform 125ms var(--ease-out), opacity 125ms var(--ease-out);
}
.tooltip[data-instant] {
  transition-duration: 0ms;
}
```

#### Use CSS Transitions Over Keyframes for Dynamic UI
```css
/* Interruptible - good for toasts, toggles */
.toast {
  transition: transform 400ms var(--ease-out);
}

/* NOT interruptible - avoid for dynamic UI */
@keyframes slideIn {
  from { transform: translateY(100%); }
  to { transform: translateY(0); }
}
```

#### Use Blur to Mask Imperfect Transitions
```css
.crossfade {
  transition: filter 200ms ease, opacity 200ms ease;
}
.crossfade.transitioning {
  filter: blur(2px);
  opacity: 0.7;
}
```
Keep blur under 20px. Heavy blur is expensive in Safari.

### Performance Rules

1. **Only animate `transform` and `opacity`** — these skip layout and paint
2. **Update `transform` directly** — not CSS variables on parent (causes recalc on all children)
3. **Framer Motion: Use full `transform` string** for hardware acceleration:
   ```jsx
   // NOT hardware accelerated
   <motion.div animate={{ x: 100 }} />

   // Hardware accelerated
   <motion.div animate={{ transform: "translateX(100px)" }} />
   ```
4. **CSS animations beat JS under load** — CSS runs off main thread
5. **Use WAAPI for programmatic CSS animations:**
   ```js
   element.animate([
     { clipPath: 'inset(0 0 100% 0)' },
     { clipPath: 'inset(0 0 0 0)' }
   ], {
     duration: 1000,
     fill: 'forwards',
     easing: 'cubic-bezier(0.77, 0, 0.175, 1)',
   });
   ```

### Accessibility

```css
@media (prefers-reduced-motion: reduce) {
  .element {
    animation: fade 0.2s ease;
    /* No transform-based motion */
  }
}
```

```jsx
const shouldReduceMotion = useReducedMotion();
const closedX = shouldReduceMotion ? 0 : '-100%';
```

### Touch Device Hover States
```css
@media (hover: hover) and (pointer: fine) {
  .element:hover {
    transform: scale(1.05);
  }
}
```

---

## Part 3: Structural Design (From Hallmark)

### Genre System

Pick ONE genre before designing. It scopes everything downstream.

| Genre | Signals | Character |
|-------|---------|-----------|
| **Editorial** (default) | Magazine, blog, portfolio, writing | Refined, measured, typographic |
| **Modern-Minimal** | SaaS, enterprise, API, dev tool | Clean, precise, functional |
| **Atmospheric** | AI tool, music, video, generative | Dark, immersive, emotional |
| **Playful** | Consumer, casual, community, onboarding | Friendly, soft, approachable |

### 21 Macrostructures

Before writing code, pick ONE macrostructure. Each is a complete page shape.

| # | Name | Description | Best For |
|---|------|-------------|----------|
| 1 | **Specimen** | Left-margin labels + huge serif + asymmetric spans + typographic CTA | Editorial, foundry, portfolio |
| 2 | **Marquee Hero** | Full-bleed hero with oversized display type, minimal body | Bold statements, launches |
| 3 | **Bento Grid** | Irregular tile grid, mixed aspect ratios | Feature showcases, dashboards |
| 4 | **Long Document** | Continuous scroll, chapter markers, generous measure | Editorial, documentation |
| 5 | **Workbench** | Dense information surface, tool-like | Admin, data tools |
| 6 | **Stat-Led** | Numbers first, proof before promise | SaaS, enterprise |
| 7 | **Manifesto** | Single statement, minimal chrome | Studio, philosophy |
| 8 | **Quote-Led** | Testimonial-driven, social proof first | Services, agencies |
| 9 | **Catalogue** | Grid of items, filterable, browsable | E-commerce, galleries |
| 10 | **Letter** | Personal, intimate, single-column | Newsletters, personal sites |
| 11 | **Gallery** | Image-forward, masonry or grid | Photography, portfolios |
| 12 | **Split Screen** | Two equal panels, text + visual | Products, apps |
| 13 | **Stacked Cards** | Vertical stack with depth/parallax | Storytelling, case studies |
| 14 | **Timeline** | Chronological, event-driven | History, roadmaps |
| 15 | **Comparison** | Side-by-side, feature tables | Pricing, competitive |
| 16 | **Dashboard** | Widget grid, data visualization | Analytics, tools |
| 17 | **Onboarding** | Step-by-step, progressive disclosure | First-run, tutorials |
| 18 | **Landing** | Single goal, focused conversion | Marketing, campaigns |
| 19 | **Editorial Spread** | Magazine-style, asymmetric | Publications, blogs |
| 20 | **Terminal** | Monospace, command-line aesthetic | Dev tools, hackers |
| 21 | **Poster** | Large type, minimal elements, bold | Events, announcements |

**Diversification Rule:** Never use the same macrostructure twice in a row. Check `.hallmark/log.json` or CSS stamps from previous builds.

### Theme System (22 Named Themes)

Each theme = OKLCH palette + font pairing + personality.

| Theme | Paper | Accent | Display | Body | Mood |
|-------|-------|--------|---------|------|------|
| **Specimen** | Light | Warm red | Italic Serif | Sans | Editorial, bold |
| **Atelier** | Light | Earthy | Italic Serif | Sans | Craft, handmade |
| **Brutal** | Light | Black | Heavy Sans | Mono | Raw, confrontational |
| **Salon** | Light | Burgundy | Roman Serif | Sans | Refined, cultural |
| **Newsprint** | Warm | Ink black | Roman Serif | Sans | Journalistic |
| **Linen** | Warm | Sage | Roman Serif | Sans | Soft, natural |
| **Studio** | Light | Forest | Italic Serif | Sans | Creative, alive |
| **Manifesto** | Light | Phosphor | Geometric Sans | Mono | Technical, declarative |
| **Terminal** | Dark | Phosphor | Mono | Mono | Hacker, code |
| **Midnight** | Dark | Electric blue | Sans | Sans | Night, focused |
| **Almanac** | Warm | Amber | Roman Serif | Sans | Traditional, warm |
| **Garden** | Light | Sage green | Sans | Serif | Organic, growing |
| **Quiet** | Light | Neutral | System Sans | System | Minimal, silent |
| **Riso** | Light | Multi | Bold Condensed | Sans | Print, graphic |
| **Sport** | Light | Vibrant | Condensed Italic | Sans | Dynamic, energetic |
| **Bloom** | Light | Soft pink | Sans | Serif | Gentle, floral |
| **Coral** | Light | Coral | Sans | Serif | Warm, inviting |
| **Violet** | Light | Deep purple | Sans | Sans | Creative, mystical |
| **Aurora** | Dark | Northern lights | Sans | Sans | Ethereal, cosmic |
| **Halo** | Light | Gold | Serif | Sans | Premium, luminous |
| **Plume** | Light | Soft | Geometric | Geometric | Playful, light |
| **Editorial** | Light | Ink | Serif | Serif | Classic, authoritative |

**Theme Diversification:** Consecutive builds must differ on at least one of:
- Paper band (dark/mid/light)
- Display style (serif/sans/mono/condensed)
- Accent hue (warm/cool/neutral/other)

### 8-State Component Discipline

Every interactive component MUST handle all 8 states:

```
1. default      - Normal appearance
2. hover        - Mouse over
3. focus-visible - Keyboard focused (visible ring)
4. active       - Being pressed/clicked
5. disabled     - Not interactive
6. loading      - Processing action
7. error        - Validation failed
8. success      - Action completed
```

```css
/* Example: Button with all 8 states */
.btn { /* default */ }
.btn:hover { /* hover */ }
.btn:focus-visible { /* focus */ outline: 2px solid var(--color-focus); }
.btn:active { transform: scale(0.97); }
.btn:disabled { opacity: 0.5; cursor: not-allowed; }
.btn[data-state="loading"] { /* loading spinner */ }
.btn[data-state="error"] { /* error styling */ }
.btn[data-state="success"] { /* success styling */ }
```

### Locked Tokens Discipline

Once a theme is selected, EVERY color and font declaration must reference a named token:

```css
/* ALLOWED */
color: var(--color-accent);
font-family: var(--font-display);

/* FORBIDDEN */
color: oklch(58% 0.16 35);
font-family: "Inter", sans-serif;
```

If a value doesn't exist as a token, add it to the token block first, then reference it.

---

## Part 4: Color System (Unified OKLCH)

### Why OKLCH?

- Perceptually uniform (unlike HSL)
- Predictable lightness (unlike OKLab)
- Wide gamut support
- Accessible by design

### Token Structure

```css
:root {
  /* Paper (backgrounds) */
  --color-paper: oklch(98% 0.01 80);
  --color-paper-2: oklch(96% 0.01 80);
  --color-paper-3: oklch(94% 0.015 80);

  /* Ink (text) */
  --color-ink: oklch(15% 0.02 280);
  --color-ink-2: oklch(35% 0.03 280);
  --color-ink-3: oklch(50% 0.04 280);

  /* Accent */
  --color-accent: oklch(58% 0.16 35);
  --color-accent-hover: oklch(52% 0.18 35);
  --color-accent-subtle: oklch(90% 0.05 35);

  /* Functional */
  --color-success: oklch(65% 0.15 145);
  --color-warning: oklch(75% 0.12 85);
  --color-error: oklch(55% 0.18 25);
  --color-info: oklch(65% 0.12 250);

  /* Focus */
  --color-focus: oklch(65% 0.15 250);

  /* Neutral tints (never pure gray) */
  --color-neutral-100: oklch(95% 0.01 80);
  --color-neutral-200: oklch(85% 0.02 80);
  --color-neutral-300: oklch(75% 0.03 80);
  --color-neutral-400: oklch(65% 0.04 80);
  --color-neutral-500: oklch(55% 0.05 80);
  --color-neutral-600: oklch(45% 0.05 80);
  --color-neutral-700: oklch(35% 0.04 80);
  --color-neutral-800: oklch(25% 0.03 80);
  --color-neutral-900: oklch(15% 0.02 80);
}
```

### Tinted Neutrals Rule

**Never use pure gray.** Every neutral must have a subtle tint:
- Warm projects: tint toward orange/yellow (hue ~60-80)
- Cool projects: tint toward blue (hue ~250-280)
- Neutral projects: still tint slightly (hue ~100 or ~260)

### Contrast Requirements

- Body text on background: minimum 4.5:1 (WCAG AA)
- Large text on background: minimum 3:1
- Focus indicators: minimum 3:1 against adjacent colors

---

## Part 5: Typography System

### Font Pairing Rules

**2+1 Discipline:**
- 1 Display font (headings, hero)
- 1 Body font (paragraphs, UI)
- Optional 1 Mono font (code, labels)

**Never use the same font for everything** (unless intentional monospace aesthetic).

### Recommended Pairings

| Display | Body | Mood |
|---------|------|------|
| Newsreader | DM Sans | Editorial, refined |
| Cormorant | Inter (banned, use DM Sans instead) | Classic, literary |
| Space Grotesk | Source Sans 3 | Technical, modern |
| Playfair Display | Source Sans 3 | Luxury, dramatic |
| Satoshi | Satoshi | Minimal, geometric |
| Plus Jakarta Sans | Plus Jakarta Sans | Friendly, approachable |
| Geist | Geist Mono | System, precise |

### Type Scale

Use fluid typography with `clamp()`:

```css
:root {
  --text-xs: clamp(0.75rem, 0.7rem + 0.25vw, 0.875rem);
  --text-sm: clamp(0.875rem, 0.8rem + 0.35vw, 1rem);
  --text-base: clamp(1rem, 0.9rem + 0.5vw, 1.125rem);
  --text-lg: clamp(1.125rem, 1rem + 0.6vw, 1.25rem);
  --text-xl: clamp(1.25rem, 1.1rem + 0.75vw, 1.5rem);
  --text-2xl: clamp(1.5rem, 1.2rem + 1.5vw, 2rem);
  --text-3xl: clamp(1.875rem, 1.4rem + 2.4vw, 2.5rem);
  --text-4xl: clamp(2.25rem, 1.6rem + 3.3vw, 3rem);
  --text-display-s: clamp(2.5rem, 1.8rem + 3.5vw, 4rem);
  --text-display: clamp(3rem, 2rem + 5vw, 6.5rem);
  --text-display-l: clamp(4rem, 2.5rem + 7.5vw, 9rem);
}
```

### Hero Headline Sizing

Size by content length:

| Length | Size Token |
|--------|-----------|
| ≤ 20 chars | `--text-display-l` |
| 21-50 chars | `--text-display` |
| 51-90 chars | `--text-display-s` |
| > 90 chars | `--text-4xl` or rewrite shorter |

Aggressive-display themes (Brutal, Riso) auto-step down one rung past 50 chars.

### Measure (Line Length)

- Body text: 45-75 characters per line
- Optimal: 66 characters
- Use `max-width: 65ch` for body paragraphs

---

## Part 6: Spacing & Layout

### 4-Point Spacing Scale

```css
:root {
  --space-3xs: 0.25rem;   /* 4px */
  --space-2xs: 0.5rem;    /* 8px */
  --space-xs: 0.75rem;    /* 12px */
  --space-sm: 1rem;       /* 16px */
  --space-md: 1.5rem;     /* 24px */
  --space-lg: 2rem;       /* 32px */
  --space-xl: 3rem;       /* 48px */
  --space-2xl: 4rem;      /* 64px */
  --space-3xl: 6rem;      /* 96px */
  --space-4xl: 8rem;      /* 128px */
}
```

### Grid Rules

- Use CSS Grid for 2D layouts
- Use Flexbox for 1D layouts
- Image-bearing grid tracks: `minmax(0, 1fr)` never bare `1fr`
- Root: `overflow-x: clip` on both `html` and `body` (never `hidden`)
- Section heads collapse to one column on mobile across every theme variant

### Asymmetry

- Prefer left-aligned text with asymmetric layouts
- Avoid centering everything
- Use negative space intentionally
- Break the grid occasionally for emphasis

---

## Part 7: Responsive Design

### Breakpoints

```css
/* Mobile-first */
/* Base: 0-374px */
/* sm: 375px */
/* md: 768px */
/* lg: 1024px */
/* xl: 1280px */
/* 2xl: 1536px */
```

### Mobile Non-Negotiables

1. **No horizontal scroll** at any width
2. **No two-line clickable text** — buttons, nav links, footer links, CTAs
3. **Image grids use `minmax(0, 1fr)`** never bare `1fr`
4. **Root has `overflow-x: clip`** on `html` and `body`
5. **Display headers wrap** via `overflow-wrap: anywhere; min-width: 0`
6. **Section heads collapse to one column** on mobile
7. **Radio-tab patterns don't scroll-jump**
8. **Touch targets minimum 44x44px**

---

## Part 8: Review Format

### Before/After Table (Required)

When reviewing UI code, use this exact format:

| Before | After | Why |
|--------|-------|-----|
| `transition: all 300ms` | `transition: transform 200ms ease-out` | Specify exact properties; avoid `all` |
| `transform: scale(0)` | `transform: scale(0.95); opacity: 0` | Nothing appears from nothing |
| `ease-in` on dropdown | `ease-out` with custom curve | `ease-in` feels sluggish |
| No `:active` state | `transform: scale(0.97)` on `:active` | Buttons must feel responsive |
| `transform-origin: center` | `transform-origin: var(--radix-popover-content-transform-origin)` | Popovers scale from trigger |

**Never use list format.** Always use markdown table with | Before | After | Why | columns.

### Pre-Emit Self-Critique

Before handing back any output, score 1-5 on six axes:

| Axis | Question |
|------|----------|
| Philosophy | Does it feel intentional, not default? |
| Hierarchy | Is visual weight distributed correctly? |
| Execution | Are tokens locked, no improvisation? |
| Specificity | Is every choice justified? |
| Restraint | Is there anything to remove? |
| Variety | Does it differ from previous work? |

Anything < 3 triggers revision. Stamp scores at top:
```css
/* Hallmark · pre-emit critique: P5 H4 E5 S4 R5 V5 */
```

---

## Part 9: Design Commands (From Impeccable)

### 23 Design Commands

| Command | Purpose | When to Use |
|---------|---------|-------------|
| `/design init` | Setup: gather context, write DESIGN.md | Start of every project |
| `/design craft` | Full shape-then-build with iteration | New page/component |
| `/design shape` | Plan UX/UI before coding | Before implementation |
| `/design document` | Generate DESIGN.md from existing code | Existing projects |
| `/design extract` | Pull reusable components into system | Refactoring |
| `/design critique` | UX review: hierarchy, clarity, resonance | Before shipping |
| `/design audit` | Technical quality: a11y, perf, responsive | Pre-launch |
| `/design polish` | Final pass, system alignment | Before commit |
| `/design bolder` | Amplify boring designs | Design feels flat |
| `/design quieter` | Tone down overly bold | Design feels loud |
| `/design distill` | Strip to essence | Over-designed |
| `/design harden` | Error handling, edge cases | Production readiness |
| `/design onboard` | First-run flows, empty states | User activation |
| `/design animate` | Add purposeful motion | Static feels dead |
| `/design colorize` | Introduce strategic color | Monochrome |
| `/design typeset` | Fix fonts, hierarchy, sizing | Typography issues |
| `/design layout` | Fix layout, spacing, rhythm | Composition broken |
| `/design delight` | Add moments of joy | Needs personality |
| `/design overdrive` | Extraordinary effects | Hero moments |
| `/design clarify` | Improve UX copy | Confusing labels |
| `/design adapt` | Adapt for different devices | Responsive issues |
| `/design optimize` | Performance improvements | Slow interactions |
| `/design live` | Visual iteration in browser | Rapid prototyping |

### Usage

```
/design audit blog           # Audit blog pages
/design polish settings      # Final pass on settings
/design bolder hero          # Make hero more impactful
/design typeset              # Fix all typography
/design animate dropdown     # Add motion to dropdown
```

---

## Part 10: Output Stamp

Every design artifact MUST start with this stamp:

```css
/* Unified Design System v2.0
 * Sources: Emil Kowalski (animation) + Hallmark (structure) + Impeccable (anti-slop)
 * Macrostructure: <name>
 * Theme: <name>
 * Genre: <editorial|modern-minimal|atmospheric|playful>
 * Tone: <one-word>
 * pre-emit critique: P# H# E# S# R# V#
 * Anti-patterns checked: 41/41 pass
 */
```

---

## Part 11: Integration with Project Lifecycle

### When to Use This System

| Lifecycle Stage | Design System Role |
|-----------------|-------------------|
| Stage 6: UI/UX Design Spec | Apply full system: genre, macrostructure, theme, tokens |
| Stage 12: Frontend Implementation | Apply animation rules, 8-state discipline, locked tokens |
| Stage 14: Testing | Run 41 anti-pattern detector |
| Stage 15: Performance | Apply animation performance rules |
| Stage 20: Final Audit | Run full design critique |

### File Outputs

For every design, emit:
1. **Component/page file** — the actual code
2. **tokens.css** — all design tokens
3. **design.md** — portable design system (optional, on request)

### Detection Script

```bash
# Run the 41-rule detector
npx design-detect src/

# Or integrated with quality gates
bash scripts/design-detect.sh src/
```

---



---

## Part 12: 3D Animation & Motion (When User Wants 3D)

### The 3D Decision Tree

```
User wants 3D effects?
    │
    ├── CSS 3D Transforms (perspective, rotateX/Y, translateZ)
    │   → Card flips, 3D carousels, tilt effects, depth shadows
    │   → Lightweight, no WebGL, works everywhere
    │   → Use: Framer Motion (motion.div with rotateX/Y) or pure CSS
    │
    ├── True 3D Scenes (meshes, lights, materials, cameras)
    │   → Product configurators, immersive landing pages, 3D art
    │   → WebGL-based, heavier, more powerful
    │   → Use: React Three Fiber (R3F) + Three.js
    │
    └── Complex Timeline Animations (scroll-driven, sequenced)
        → Scroll-triggered 3D narratives, parallax depth
        → Precise control, timeline-based
        → Use: GSAP + ScrollTrigger
```

### Tier 1: CSS 3D + Framer Motion (Lightweight)

For card flips, tilts, carousels, depth effects — no WebGL needed.

```tsx
// 3D Card Flip with Framer Motion
<motion.div
  initial={{ rotateY: 0 }}
  whileHover={{ rotateY: 180 }}
  transition={{ duration: 0.6, ease: "easeInOut" }}
  style={{ transformStyle: "preserve-3d", perspective: 1000 }}
>
  <div className="front">Front</div>
  <div className="back" style={{ backfaceVisibility: "hidden", transform: "rotateY(180deg)" }}>
    Back
  </div>
</motion.div>

// 3D Tilt on Hover
<motion.div
  whileHover={{
    rotateX: 5,
    rotateY: -5,
    translateZ: 50,
    transition: { duration: 0.3, ease: "easeOut" }
  }}
  style={{ transformStyle: "preserve-3d", perspective: 800 }}
>
  Content with depth
</motion.div>
```

### Tier 2: R3F + Three.js (True 3D/WebGL)

For product models, immersive scenes, 3D art.

```bash
npm install three @react-three/fiber @react-three/drei
npm install framer-motion-3d  # optional, for animating R3F meshes
```

```tsx
import { Canvas } from "@react-three/fiber";
import { OrbitControls, Environment } from "@react-three/drei";
import { motion } from "framer-motion-3d";

<Canvas camera={{ position: [0, 0, 5], fov: 45 }}>
  <ambientLight intensity={0.5} />
  <directionalLight position={[5, 5, 5]} />

  <motion.mesh
    whileHover={{ scale: 1.1 }}
    whileTap={{ scale: 0.9 }}
    transition={{ type: "spring", stiffness: 100 }}
  >
    <boxGeometry args={[1, 1, 1]} />
    <meshStandardMaterial color="#4ecdc4" />
  </motion.mesh>

  <OrbitControls />
  <Environment preset="city" />
</Canvas>
```

### Tier 3: GSAP + ScrollTrigger (Scroll-Driven 3D)

For complex sequenced 3D animations on scroll.

```tsx
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

gsap.to(".cube", {
  rotateX: 360,
  rotateY: 360,
  scrollTrigger: {
    trigger: ".container",
    start: "top top",
    end: "bottom bottom",
    scrub: 1,
  }
});
```

### 3D Anti-Patterns (Rules 42-50)

| # | Rule | Fix |
|---|------|-----|
| 42 | 3D without `transform-style: preserve-3d` | Always set on parent |
| 43 | 3D without `perspective` | Set on container |
| 44 | Heavy R3F on mobile without detection | Use `PerformanceMonitor` |
| 45 | 3D text without fallbacks | Provide 2D fallback |
| 46 | Unoptimized 3D models | Use Draco, LOD |
| 47 | No loading state for 3D assets | Use `<Suspense>` + `<Loader>` |
| 48 | 3D without `prefers-reduced-motion` | Respect reduced motion |
| 49 | Excessive draw calls | Merge geometries, use instances |
| 50 | Real-time shadows on mobile | Use baked shadows or disable |

### 3D Decision Table

| Need | Tool | Bundle |
|------|------|--------|
| Card flips, tilts | Framer Motion 3D | ~30KB |
| 3D carousels | CSS 3D + Framer Motion | ~30KB |
| Product models | R3F + Three.js | ~200KB+ |
| Immersive scenes | R3F + shaders | ~300KB+ |
| Scroll 3D narrative | GSAP + ScrollTrigger | ~80KB |

### 3D Token Additions

```css
:root {
  --3d-perspective: 1000px;
  --3d-perspective-origin: center;
  --3d-rotate-duration: 0.6s;
  --3d-tilt-max: 10deg;
  --3d-depth-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
  --3d-transition: transform 0.5s cubic-bezier(0.23, 1, 0.32, 1);
}
```

### When User Says "I Want 3D Website"

1. **Clarify:** "What kind of 3D?" (card effects, product models, immersive scene, scroll narrative)
2. **Check performance budget** — mobile users? CSS 3D primary, R3F enhancement
3. **Apply base design system rules** — 41 anti-patterns, OKLCH, typography, 8-states
4. **Add 3D-specific rules** — anti-patterns 42-50, performance rules, accessibility
5. **Output** — component code, 3D scene code (if R3F), tokens.css, performance notes


## Summary: The Unified Design Checklist

Before shipping ANY UI:

```
□ Anti-patterns: 41/41 pass (50/50 if 3D)
□ Genre selected and stated
□ Macrostructure picked (not repeated from last)
□ Theme picked (differs from last on 1+ axis)
□ Tokens locked, no inline values
□ 8 states handled for all interactive elements
□ Animation follows decision framework
□ OKLCH colors with tinted neutrals
□ 2+1 font discipline
□ Fluid type scale with clamp()
□ 4-point spacing scale
□ Mobile responsive at 320/375/414/768px
□ prefers-reduced-motion supported
□ Focus-visible with visible ring
□ Pre-emit critique scored ≥3 on all axes
□ Output stamped with metadata
□ 3D: perspective + preserve-3d set (if 3D)
□ 3D: PerformanceMonitor for R3F (if 3D)
□ 3D: Loading state for 3D assets (if 3D)
□ 3D: Mobile fallback for 3D transforms (if 3D)
```
