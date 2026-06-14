# taste-skill — anti-slop dials + structure rules (merged into Lily)

Source: https://github.com/Leonxlnx/taste-skill (MIT). Install upstream: `npx skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend`. Distilled rules below.

**When Lily uses it:** every build/redesign — set the dials from the brief and enforce the structure rules; cited in `audit ui` for layout sameness.

## Pre-flight (before any UI code)
Output a short design plan: chosen Hero layout, component arsenal, fonts, and motion — derived deterministically from the brief, not improvised. Confirm: nav present, clear hero, real value, clear action.

## Three dials (1–10), set from the brief (baseline 8 / 6 / 4)
- **DESIGN_VARIANCE** — 1 = perfect symmetry, 10 = artsy chaos. **>4 ⇒ anti-center bias:** no centered hero/H1; use split-screen, left-content/right-asset, asymmetric whitespace, or scroll-pinned.
- **MOTION_INTENSITY** — 1 = static, 10 = cinematic/physics. *"Motion claimed = motion shown"*: if >4 the page must actually move (hero entry, scroll-reveal, hover physics); else drop to 3 and ship clean static. Every animation must be **motivated** (hierarchy / storytelling / feedback / state) — never "looked cool". Never half-build motion (cut-off ScrollTriggers, missing cleanups).
- **VISUAL_DENSITY** — 1 = airy gallery, 10 = packed cockpit. >7 ⇒ generic card containers banned; metrics breathe in plain layout.

### Dial inference (design read → values)
| Signal | VAR | MOT | DEN |
|---|---|---|---|
| minimalist / clean / calm / editorial / Linear-style | 5-6 | 3-4 | 2-3 |
| premium consumer / Apple-y / luxury / brand | 7-8 | 5-7 | 3-4 |
| playful / wild / Dribbble / Awwwards / experimental / agency | 9-10 | 8-10 | 3-4 |
| landing / portfolio / marketing (default) | 7-9 | 6-8 | 3-5 |
| trust-first / public-sector / regulated / a11y-critical | 3-4 | 2-3 | 4-5 |
| redesign-preserve | match | +1 | match |
| redesign-overhaul | +2 | +2 | match |

## Brief → design-system map (use the official package; don't hand-recreate)
SaaS/indie you own → shadcn/ui + Tailwind v4 · Google-ish → Material 3 · enterprise/data-dense → Carbon · Shopify admin → Polaris · Atlassian → Atlaskit · GitHub-style → Primer · gov → govuk-frontend/uswds · accessible React foundation → Radix Themes. **Don't import a system's tokens then override 90%.**

## Structure rules (enforced)
- **Bento cell-count:** exactly as many cells as content — never a blank tile. **Bento background diversity:** ≥2–3 cells need real variation (image, brand gradient — not AI-purple, pattern, tint); no all-white-on-white text cards.
- **Zigzag cap:** ≤2 consecutive image+text-split sections; the 3rd is a fail — break with full-width/stack/bento/marquee.
- **Scroll:** `window.addEventListener("scroll", …)` banned. Use IntersectionObserver, CSS `animation-timeline: view()`, Motion `useScroll()`/`whileInView`, or GSAP `ScrollTrigger` (isolated leaf + `useEffect` cleanup). Prefer `whileInView` for simple "appear on enter".
- **No decorative `01 / 4` pagination** on images/tiles; **zero em dashes** anywhere (use `-`).
- **8 states** on every interactive element: default·hover·focus·active·disabled·loading·error·success.

## Canonical GSAP skeleton (sticky-stack scroll) — wrap reduced-motion + cleanup
```tsx
"use client";
import { useRef, useEffect } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useReducedMotion } from "motion/react";
gsap.registerPlugin(ScrollTrigger);

export function StickyStack({ cards }: { cards: React.ReactNode[] }) {
  const ref = useRef<HTMLDivElement>(null);
  const reduce = useReducedMotion();
  useEffect(() => {
    if (reduce || !ref.current) return;            // honor reduced-motion
    const ctx = gsap.context(() => {
      const els = gsap.utils.toArray<HTMLElement>(".stack-card");
      els.forEach((card, i) => {
        if (i === els.length - 1) return;
        ScrollTrigger.create({ trigger: card, start: "top top", endTrigger: els[els.length-1], end: "top top", pin: true, pinSpacing: false });
        gsap.to(card, { scale: 0.92, opacity: 0.55, ease: "none",
          scrollTrigger: { trigger: els[i+1], start: "top bottom", end: "top top", scrub: true } });
      });
    }, ref);
    return () => ctx.revert();                      // teardown
  }, [reduce]);
  return <div ref={ref} className="relative">{cards.map((c,i)=>(
    <div key={i} className="stack-card sticky top-0 min-h-[100dvh] flex items-center justify-center">{c}</div>))}</div>;
}
```
Pattern: pin every card except the last; the shrink/fade is driven by the NEXT card's trigger. For simple "appear on enter", prefer Motion `whileInView` (no ScrollTrigger needed).
