# Playwright — visual / responsive / a11y UI testing (merged into Lily)

Source: https://github.com/microsoft/playwright (Apache-2.0). The engine Lily uses to actually verify UI instead of claiming it works.

**When Lily uses it:** any "test ui/ux", "responsive test", "a11y test", or the live-visual half of a website audit. Mirrors the Lily Result Structure Proof rule: "tested" = Playwright ran and the result is stated with evidence.

## Setup (once)
```bash
npm i -D @playwright/test @axe-core/playwright
npx playwright install
```

## Core commands
```bash
npx playwright screenshot --viewport-size=375,812 http://localhost:3000 mobile.png
npx playwright screenshot --viewport-size=1280,800 http://localhost:3000 desktop.png
npx playwright codegen http://localhost:3000      # record a flow
npx playwright test --ui                           # interactive runner
npx playwright test --trace on                     # capture a trace
```

## What every UI test asserts (`tests/ui.spec.ts`)
- **Responsive:** screenshot at 320 / 375 / 414 / 768 / 1280; `scrollWidth <= clientWidth` (no horizontal scroll) at each.
- **No console errors / failed requests:** listen on `page.on('console')` + `page.on('requestfailed')`.
- **Accessibility (axe):**
  ```ts
  import AxeBuilder from '@axe-core/playwright';
  const { violations } = await new AxeBuilder({ page }).analyze();
  expect(violations).toEqual([]);
  ```
- **Focus + targets:** Tab shows a visible focus ring; clickable targets ≥ 44px on mobile.
- **Key flows reachable:** nav, primary CTA, form submit.

## Reporting
Inspect the breakpoint screenshots; list console errors, axe violations, overflow failures; fix and re-run. Never report "works" without the run. For an external live URL, run against the URL directly; for a local app, start the dev server first.
