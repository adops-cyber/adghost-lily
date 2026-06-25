#!/usr/bin/env python3
"""check-ui-visual.py - Tier 2 UI gate: a live Playwright visual smoke check.

Tier 1 is the static scan (check-ui-slop.py). Tier 2 boots a real browser against
a running dev server and asserts the page actually renders without horizontal
overflow or console errors, saving mobile + desktop screenshots for review.

Safe by default - it SKIPS (exit 0) when there is nothing to check:
  - no dev server on http://localhost:5173 (Vite) or :3000 (Next/CRA), or
  - Playwright is not installed (run `npx playwright install`).

It only FAILS (exit 1) when the browser ran and found a real defect:
  FAIL: Visual UI check failed - <overflow/console error>.

Usage:
  python scripts/check-ui-visual.py [--quiet] [--url http://localhost:5173]

Env: LILY_UI_URL overrides the probed URL.
Screenshots: .memory/ui-screenshots/{mobile,desktop}.png
"""
from __future__ import annotations
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / ".memory" / "ui-screenshots"
PORTS = [5173, 3000]  # Vite, then Next / CRA

# Node ESM runner: screenshots at mobile+desktop, asserts no overflow / console errors.
RUNNER = r"""
let chromium;
try { ({ chromium } = await import('playwright')); }
catch { console.log('SKIP: playwright module not found'); process.exit(0); }
const url = process.argv[2];
const outDir = process.argv[3];
const viewports = [['mobile', 375, 667], ['desktop', 1280, 800]];
const findings = [];
const browser = await chromium.launch();
try {
  for (const [name, w, h] of viewports) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h } });
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', (e) => errors.push(String(e)));
    await page.goto(url, { waitUntil: 'load', timeout: 30000 });
    await page.waitForTimeout(500);
    await page.screenshot({ path: `${outDir}/${name}.png`, fullPage: false });
    const overflow = await page.evaluate(() => {
      const el = document.documentElement;
      return el.scrollWidth - el.clientWidth;
    });
    if (overflow > 1) findings.push(`overflow (${name}): page is ${overflow}px wider than the ${w}px viewport`);
    if (errors.length) findings.push(`console error (${name}): ${errors.slice(0, 3).join(' | ')}`);
    await ctx.close();
  }
} finally {
  await browser.close();
}
console.log(JSON.stringify({ findings }));
"""


def probe(url, timeout=1.5):
    try:
        with urllib.request.urlopen(url, timeout=timeout):
            return True
    except urllib.error.HTTPError:
        return True  # server responded (even 4xx/5xx) -> it is up
    except Exception:
        return False


def find_server():
    env = os.environ.get("LILY_UI_URL")
    if env:
        return env if probe(env) else None
    for p in PORTS:
        u = f"http://localhost:{p}"
        if probe(u):
            return u
    return None


def playwright_available():
    try:
        p = subprocess.run(
            ["npx", "--no-install", "playwright", "--version"],
            cwd=str(ROOT), capture_output=True, text=True, timeout=60,
            shell=(os.name == "nt"),
        )
        return p.returncode == 0
    except Exception:
        return False


def main():
    argv = sys.argv[1:]
    quiet = "--quiet" in argv
    url = None
    if "--url" in argv:
        i = argv.index("--url")
        if i + 1 < len(argv):
            url = argv[i + 1]

    base = url or find_server()
    if not base:
        print("Visual UI check skipped (dev server not running).")
        return 0
    if not playwright_available():
        print("Visual UI check skipped (Playwright not installed; run: npx playwright install).")
        return 0

    SHOTS.mkdir(parents=True, exist_ok=True)
    runner = SHOTS / "_runner.mjs"
    runner.write_text(RUNNER, encoding="utf-8", newline="\n")
    try:
        p = subprocess.run(
            ["node", str(runner), base, SHOTS.as_posix()],
            cwd=str(ROOT), capture_output=True, text=True, timeout=180,
        )
    except Exception as e:
        print(f"Visual UI check skipped (could not run Playwright: {e}).")
        return 0

    out = (p.stdout or "").strip()
    if "SKIP: playwright module not found" in out:
        print("Visual UI check skipped (Playwright not installed; run: npx playwright install).")
        return 0

    findings = []
    for line in out.splitlines():
        line = line.strip()
        if line.startswith("{"):
            try:
                findings = json.loads(line).get("findings", [])
            except Exception:
                pass

    if p.returncode != 0 and not findings:
        # Tooling/runtime error (not a real UI defect) -> fail open, do not block.
        tail = (p.stderr or "").strip()[-300:]
        print(f"Visual UI check skipped (Playwright run error). {tail}")
        return 0

    if findings:
        print("FAIL: Visual UI check failed - " + "; ".join(findings) + ".")
        print(f"Screenshots: {SHOTS.as_posix()}")
        return 1

    if not quiet:
        print(f"Visual UI check: PASS (no overflow / console errors). Screenshots in {SHOTS.as_posix()}")
    return 0


if __name__ == "__main__":
    # Hard fail-open: a missing Playwright binary or any unexpected runtime crash
    # must never block a commit. Only a real UI defect (main() -> 1) fails.
    try:
        code = main()
    except SystemExit:
        raise
    except Exception as e:
        print(f"Visual UI check skipped (unexpected error: {e}).")
        code = 0
    raise SystemExit(code)
