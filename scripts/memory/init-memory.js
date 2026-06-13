#!/usr/bin/env node
const fs = require("fs");
const path = require("path");

const templates = {
  "templates/memory/CLAUDE_MEMORY.md": ".skill/memory/CLAUDE.md",
  "templates/memory/memory-config.json": ".skill/memory/config.json",
  "templates/memory/project-memory-template.json": ".skill/memory/knowledge/project.json",
  "templates/memory/architecture-memory-template.json": ".skill/memory/knowledge/architecture.json",
  "templates/memory/patterns-memory-template.json": ".skill/memory/knowledge/patterns.json",
  "templates/memory/bugs-memory-template.json": ".skill/memory/knowledge/bugs.json",
};

function copyIfMissing(src, dest) {
  if (!fs.existsSync(src) || fs.existsSync(dest)) return;
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.copyFileSync(src, dest);
  console.log(`created ${dest}`);
}

for (const [src, dest] of Object.entries(templates)) copyIfMissing(src, dest);

const sessionFile = ".skill/memory/sessions/current.json";
if (!fs.existsSync(sessionFile)) {
  fs.mkdirSync(path.dirname(sessionFile), { recursive: true });
  fs.writeFileSync(sessionFile, JSON.stringify({
    started_at: new Date().toISOString(),
    last_activity: new Date().toISOString(),
    agent: "",
    stage: 1,
    active_task: "",
    files_touched: [],
    commands_run: [],
    errors_encountered: [],
    decisions_made: [],
    commits_made: [],
    next_tasks: [],
    summary: ""
  }, null, 2) + "\n");
  console.log(`created ${sessionFile}`);
}
