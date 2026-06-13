#!/usr/bin/env node
const fs = require("fs");
const path = require("path");
const { execFileSync } = require("child_process");

const MEMORY_DIR = ".skill/memory";
const SESSION_FILE = path.join(MEMORY_DIR, "sessions", "current.json");
const PROJECT_FILE = path.join(MEMORY_DIR, "knowledge", "project.json");

function runGit(args) {
  return execFileSync("git", args, { encoding: "utf8" }).trim();
}

function readJson(file, fallback) {
  try { return JSON.parse(fs.readFileSync(file, "utf8")); }
  catch { return fallback; }
}

function writeJson(file, data) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, JSON.stringify(data, null, 2) + "\n");
}

function main() {
  if (!fs.existsSync(MEMORY_DIR)) process.exit(0);

  const commit = {
    hash: runGit(["rev-parse", "HEAD"]),
    message: runGit(["log", "-1", "--pretty=%B"]).split("\n")[0],
    files: runGit(["diff-tree", "--no-commit-id", "--name-only", "-r", "HEAD"]).split("\n").filter(Boolean),
    author: runGit(["log", "-1", "--pretty=%an"]),
    date: runGit(["log", "-1", "--pretty=%ci"]),
  };

  const now = new Date().toISOString();
  const session = readJson(SESSION_FILE, {
    started_at: now,
    last_activity: now,
    commits_made: [],
    files_touched: [],
    commands_run: [],
    errors_encountered: [],
    decisions_made: [],
    next_tasks: [],
  });

  session.last_activity = now;
  session.commits_made = Array.isArray(session.commits_made) ? session.commits_made : [];
  session.commits_made.push(commit);
  session.commits_made = session.commits_made.slice(-50);

  const touched = new Set([...(session.files_touched || []), ...commit.files]);
  session.files_touched = Array.from(touched).slice(-200);
  writeJson(SESSION_FILE, session);

  if (fs.existsSync(PROJECT_FILE)) {
    const project = readJson(PROJECT_FILE, {});
    project.updated_at = now;
    writeJson(PROJECT_FILE, project);
  }

  console.log(`Memory updated with commit ${commit.hash.slice(0, 8)}`);
}
main();
