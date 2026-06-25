#!/usr/bin/env node
/**
 * adghost-lily installer.
 *
 * Copies the Lily skill pack (skill files, IDE rules, references, scripts,
 * templates, prompts, agent files) into the current repo.
 *
 * Data-loss safe: by default it NEVER overwrites a file that already exists in
 * your repo (so your own CLAUDE.md / .cursor config / scripts are untouched).
 * Pass --force to overwrite existing files (e.g. to update Lily in place).
 *
 *   npx adghost-lily            # install into the current directory
 *   npx adghost-lily --force    # overwrite existing Lily files (update)
 */
import {
  existsSync,
  mkdirSync,
  readdirSync,
  statSync,
  copyFileSync,
} from "node:fs";
import { dirname, join, relative } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const PKG_ROOT = join(HERE, "..");
const TARGET = process.cwd();
const force = process.argv.includes("--force");

// Lily-owned namespaces (dirs) + root agent/config files to install.
const ASSETS = [
  "skills",
  "references",
  "templates",
  "prompts",
  "scripts",
  ".claude",
  ".cursor",
  ".codex",
  "AGENTS.md",
  "CLAUDE.md",
  "GEMINI.md",
  "ANTIGRAVITY.md",
  ".windsurfrules",
  "VERSION",
];

let copied = 0;
let skipped = 0;

// User-owned IDE config that --force must NEVER overwrite: a Lily update should
// refresh the skill/rules/scripts but preserve the user's personal hooks and
// settings. These paths are only ever written when they do not already exist.
const PROTECTED = new Set([
  ".claude/settings.json",
  ".claude/settings.local.json",
  ".cursor/hooks.json",
  ".agents/hooks.json",
]);

function copyFileSafe(src, dest) {
  const rel = relative(TARGET, dest).split(/[\\/]/).join("/");
  const overwrite = force && !PROTECTED.has(rel);
  if (existsSync(dest) && !overwrite) {
    skipped++;
    return;
  }
  mkdirSync(dirname(dest), { recursive: true });
  copyFileSync(src, dest);
  copied++;
}

function walk(srcDir, destDir) {
  for (const entry of readdirSync(srcDir, { withFileTypes: true })) {
    const s = join(srcDir, entry.name);
    const d = join(destDir, entry.name);
    if (entry.isDirectory()) walk(s, d);
    else if (entry.isFile()) copyFileSafe(s, d);
  }
}

function installEntry(name) {
  const src = join(PKG_ROOT, name);
  if (!existsSync(src)) return;
  const dest = join(TARGET, name);
  if (statSync(src).isDirectory()) walk(src, dest);
  else copyFileSafe(src, dest);
}

// Seed working memory from the template so a fresh install is immediately
// valid (100/100). Never clobbers an existing .memory/hot-memory.md.
function initMemory() {
  const tpl = join(PKG_ROOT, "templates", "memory", "CLAUDE_MEMORY.md");
  const dest = join(TARGET, ".memory", "hot-memory.md");
  if (existsSync(dest) || !existsSync(tpl)) return;
  mkdirSync(dirname(dest), { recursive: true });
  copyFileSync(tpl, dest);
  copied++;
}

if (PKG_ROOT === TARGET) {
  console.error(
    "adghost-lily: refusing to install into the package directory itself.\n" +
      "Run this from your project root (e.g. `cd my-app && npx adghost-lily`)."
  );
  process.exit(1);
}

console.log("Installing Lily (built by AdGhost) into:");
console.log("  " + TARGET + (force ? "   [--force: overwriting existing files]" : ""));
console.log("");

for (const a of ASSETS) installEntry(a);
initMemory();

console.log(
  `Done. ${copied} file(s) copied, ${skipped} skipped` +
    (skipped && !force ? " (already existed; re-run with --force to overwrite)" : "") +
    "."
);
console.log("");
console.log("Next:");
console.log("  1) python scripts/check-lily-install.py   # verify install (expect 100/100)");
console.log("  2) python scripts/setup-hooks.py          # wire journal + security hooks (once per machine)");
console.log("  3) Type /lily (or /al) in your AI IDE to start.");
