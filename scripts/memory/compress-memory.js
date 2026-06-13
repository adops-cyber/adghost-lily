#!/usr/bin/env node
const fs = require("fs");
const path = require("path");

const SESSIONS_DIR = ".skill/memory/sessions";
const ARCHIVE_DIR = path.join(SESSIONS_DIR, "archive");
const RETENTION_DAYS = Number(process.env.MEMORY_RETENTION_DAYS || 7);

function readJson(file) { return JSON.parse(fs.readFileSync(file, "utf8")); }
function writeJson(file, data) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, JSON.stringify(data, null, 2) + "\n");
}
function compressSession(session) {
  return {
    date: session.started_at ? String(session.started_at).split("T")[0] : "unknown",
    summary: session.summary || "No summary",
    agent: session.agent || "unknown",
    stage: session.stage || null,
    active_task: session.active_task || "",
    commits_count: Array.isArray(session.commits_made) ? session.commits_made.length : 0,
    files_touched: Array.isArray(session.files_touched) ? session.files_touched.slice(-25) : [],
    key_decisions: (session.decisions_made || []).slice(-10),
    errors_fixed: (session.errors_encountered || []).slice(-10),
    next_tasks: (session.next_tasks || []).slice(-10),
    compressed_at: new Date().toISOString(),
  };
}
function main() {
  if (!fs.existsSync(SESSIONS_DIR)) {
    console.log("No sessions directory found.");
    return;
  }
  fs.mkdirSync(ARCHIVE_DIR, { recursive: true });
  let count = 0;
  for (const file of fs.readdirSync(SESSIONS_DIR)) {
    if (file === "current.json" || file === "archive" || !file.endsWith(".json")) continue;
    const sessionPath = path.join(SESSIONS_DIR, file);
    const stats = fs.statSync(sessionPath);
    const ageDays = (Date.now() - stats.mtimeMs) / (1000 * 60 * 60 * 24);
    if (ageDays <= RETENTION_DAYS) continue;
    writeJson(path.join(ARCHIVE_DIR, file), compressSession(readJson(sessionPath)));
    fs.unlinkSync(sessionPath);
    count += 1;
  }
  console.log(`Compressed ${count} old session file(s).`);
}
main();
