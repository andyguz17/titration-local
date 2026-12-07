#!/usr/bin/env node
// The local gate before a pull request, scoped like CI: it reads the `changes` filters of
// .github/workflows/ci.yml, maps the files changed since origin/main to CI's areas and runs only
// the commands CI would run for them. Heavy areas (titration, ingest: PostgreSQL containers)
// run under a machine-wide lock so two worktrees never run them at once.
//
//   node <root>/.claude/workflow/gate.js <slug> [--dry-run] [--base origin/main]
//   node <root>/.claude/workflow/gate.js --cwd <checkout> [--dry-run]
//
// Prints one line per command with its result, then GREEN or `RED · <command> · <first error line>`.
// The full output of every command goes to features/<slug>/gate.log (or the scratch log printed at the end).

const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const { spawnSync } = require("node:child_process");

const ROOT = "/home/andres/Helios/titration";
const WORKFLOW = __dirname;
const LOCK = path.join(WORKFLOW, "locks", "gate.lock");
// The newest installed Node 26 (a pinned patch version broke the gate when nvm moved to 26.13.1, 2026-11-22).
const NODE_ROOT = "/home/andres/.nvm/versions/node";
const NODE_BIN = path.join(
  NODE_ROOT,
  require("node:fs").readdirSync(NODE_ROOT).filter((d) => d.startsWith("v26."))
    .sort((a, b) => a.localeCompare(b, undefined, { numeric: true })).pop(),
  "bin",
);
const ENV = {
  ...process.env,
  PATH: `${NODE_BIN}:/home/andres/.dotnet:/home/andres/.dotnet/tools:${ROOT}/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin`,
  DOTNET_ROOT: "/home/andres/.dotnet",
  SSL_CERT_DIR: "/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs",
  DOTNET_CLI_TELEMETRY_OPTOUT: "1",
};
const SHIFTED_FILES = [
  "apphost/apphost.cs", "apphost/PostgresHosting.cs", "apphost/SnapshotSecrets.cs", "apphost/SqlServerHosting.cs",
  "apphost/PythonRuntimeHosting.cs", "services/titration/Titration.Api/Properties/launchSettings.json",
  "services/ingest/Ingest.Api/Properties/launchSettings.json", "services/mcp/Properties/launchSettings.json",
];
const COMPOSE_ENV = {
  POSTGRES_PASSWORD: "ci", HFS_DB_PASSWORD: "ci", TITRATION_DB_PASSWORD: "ci", INGEST_DB_PASSWORD: "ci",
  ASSISTANT_DB_PASSWORD: "ci", HIE_DB_PASSWORD: "ci", DOCKER_GID: "0",
};
const COMPOSE_RUNTIME_ENV = {
  TITRATION_PYTHON_RUNTIME_DEPLOY_VOLUME: "ci-runtime-deploy", TITRATION_PYTHON_RUNTIME_PROGRAMS_VOLUME: "ci-runtime-programs",
  TITRATION_PYTHON_RUNTIME_HELPERS_ENVIRONMENT: "ci-helpers-content-id", TITRATION_PYTHON_RUNTIME_CANARY_INTERVAL_MS: "1280000",
  TITRATION_PYTHON_RUNTIME_INGEST_QUEUE_CAP: "1", TITRATION_PYTHON_RUNTIME_TITRATION_TOKEN_FILE: "/tmp/ci-titration.token",
  TITRATION_PYTHON_RUNTIME_INGEST_TOKEN_FILE: "/tmp/ci-ingest.token", TITRATION_PYTHON_RUNTIME_PROVISIONING_FILE: "/tmp/ci-runtime.json",
};

// What CI runs per area (ci.yml jobs). `heavy` areas take the lock. `images` is CI-only.
const AREA_COMMANDS = {
  web: [{ cmd: "pnpm turbo run check build test --filter=@titration/web --filter=@helios/ui --filter=titration-mvp" }],
  titration: [
    { cmd: "pnpm turbo run check --filter=@titration/titration" },
    { cmd: "pnpm turbo run test --filter=@titration/titration", heavy: true },
  ],
  ingest: [
    { cmd: "pnpm turbo run check --filter=@titration/ingest" },
    { cmd: "pnpm turbo run test --filter=@titration/ingest", heavy: true },
  ],
  "mcp-assistant": [{ cmd: "pnpm turbo run check build test --filter=@titration/mcp --filter=@titration/assistant" }],
  packages: [{ cmd: "pnpm turbo run check build test --filter=@titration/fhir-load --filter=@titration/titration-transforms" }],
  compose: [
    { cmd: "docker compose -f infra/compose/compose.yaml config -q", env: COMPOSE_ENV },
    { cmd: "docker compose -f infra/compose/compose.yaml -f infra/compose/compose.python-runtime.yaml config -q", env: { ...COMPOSE_ENV, ...COMPOSE_RUNTIME_ENV } },
  ],
  images: [],
};
// Local-only extras from the pre-push skill, by path.
const EXTRAS = [
  { match: /^docs\/design\/mockups\/([^/]+)\//, cmd: (m) => `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/${m[1]}` },
];

const argv = process.argv.slice(2);
const dryRun = argv.includes("--dry-run");
const base = argv.includes("--base") ? argv[argv.indexOf("--base") + 1] : "origin/main";
let slug = null;
let cwd = process.cwd();
if (argv.includes("--cwd")) cwd = path.resolve(argv[argv.indexOf("--cwd") + 1]);
else if (argv[0] && !argv[0].startsWith("--")) {
  slug = argv[0];
  const stateFile = path.join(WORKFLOW, "features", slug, "state.json");
  if (!fs.existsSync(stateFile)) die(`unknown feature ${slug}`);
  const state = JSON.parse(fs.readFileSync(stateFile, "utf8"));
  cwd = state.worktree || ROOT;
}
const logFile = slug ? path.join(WORKFLOW, "features", slug, "gate.log") : path.join(os.tmpdir(), `gate-${Date.now()}.log`);

function die(message) {
  console.log(`RED · gate · ${message}`);
  process.exit(1);
}

function git(args) {
  const done = spawnSync("git", args, { cwd, env: ENV, encoding: "utf8" });
  if (done.status !== 0) die(`git ${args.join(" ")}: ${(done.stderr || "").trim().split("\n")[0]}`);
  return done.stdout;
}

// ---- ci.yml filters -------------------------------------------------------------------------

function parseFilters(yaml) {
  const lines = yaml.split("\n");
  const start = lines.findIndex((l) => /^\s*filters:\s*\|\s*$/.test(l));
  if (start < 0) die("ci.yml has no `filters: |` block");
  const blockIndent = lines[start].match(/^\s*/)[0].length;
  const block = [];
  for (let i = start + 1; i < lines.length; i++) {
    const line = lines[i];
    if (line.trim() === "") continue;
    if (line.match(/^\s*/)[0].length <= blockIndent) break;
    block.push(line);
  }
  const indent = Math.min(...block.map((l) => l.match(/^\s*/)[0].length));
  const filters = {};
  const anchors = {};
  let current = null;
  for (const raw of block) {
    const line = raw.slice(indent).replace(/\s+#.*$/, "").trimEnd();
    if (line.trim().startsWith("#") || line.trim() === "") continue;
    let m;
    if ((m = line.match(/^([\w-]+):\s*(?:&([\w-]+))?\s*$/))) {
      current = m[1];
      filters[current] = [];
      if (m[2]) anchors[m[2]] = filters[current];
    } else if ((m = line.match(/^\s+-\s+\*([\w-]+)\s*$/))) {
      if (!anchors[m[1]]) die(`ci.yml: unknown anchor *${m[1]}`);
      filters[current].push(...anchors[m[1]]);
    } else if ((m = line.match(/^\s+-\s+(.+)$/))) {
      filters[current].push(m[1].trim().replace(/^["']|["']$/g, ""));
    } else {
      die(`ci.yml filters: cannot read line "${line}"`);
    }
  }
  return filters;
}

function globToRegExp(glob) {
  let re = "";
  for (let i = 0; i < glob.length; i++) {
    const c = glob[i];
    if (c === "*") {
      if (glob[i + 1] === "*") {
        const slash = glob[i + 2] === "/";
        re += slash ? "(?:.*/)?" : ".*";
        i += slash ? 2 : 1;
      } else re += "[^/]*";
    } else if (c === "?") re += "[^/]";
    else re += c.replace(/[.+^${}()|[\]\\]/g, "\\$&");
  }
  return new RegExp(`^${re}$`);
}

function areasFor(files, filters) {
  const hit = {};
  for (const [area, globs] of Object.entries(filters)) {
    const regs = globs.map(globToRegExp);
    const matched = files.filter((f) => regs.some((r) => r.test(f)));
    if (matched.length && area !== "shared") hit[area] = matched;
  }
  return hit;
}

// ---- lock ----------------------------------------------------------------------------------

function pidAlive(pid) {
  try {
    process.kill(pid, 0);
    return true;
  } catch {
    return false;
  }
}

function acquireLock(label) {
  fs.mkdirSync(path.dirname(LOCK), { recursive: true });
  let said = false;
  for (;;) {
    try {
      fs.mkdirSync(LOCK);
      fs.writeFileSync(path.join(LOCK, "owner.json"), JSON.stringify({ pid: process.pid, slug: slug || cwd, label, since: new Date().toISOString() }));
      return;
    } catch {
      let owner = {};
      try {
        owner = JSON.parse(fs.readFileSync(path.join(LOCK, "owner.json"), "utf8"));
      } catch {}
      if (!owner.pid || !pidAlive(owner.pid)) {
        fs.rmSync(LOCK, { recursive: true, force: true });
        continue;
      }
      if (!said) {
        console.log(`  waiting for the gate lock held by ${owner.slug} (pid ${owner.pid}, since ${owner.since})`);
        said = true;
      }
      spawnSync("sleep", ["15"]);
    }
  }
}

function releaseLock() {
  try {
    const owner = JSON.parse(fs.readFileSync(path.join(LOCK, "owner.json"), "utf8"));
    if (owner.pid === process.pid) fs.rmSync(LOCK, { recursive: true, force: true });
  } catch {}
}

// ---- run -----------------------------------------------------------------------------------

function runCommand(step) {
  const started = Date.now();
  fs.appendFileSync(logFile, `\n$ ${step.cmd}\n`);
  const done = spawnSync("bash", ["-lc", step.cmd], { cwd, env: { ...ENV, ...(step.env || {}) }, encoding: "utf8", maxBuffer: 256 * 1024 * 1024 });
  const output = `${done.stdout || ""}${done.stderr || ""}`;
  fs.appendFileSync(logFile, output);
  const seconds = Math.round((Date.now() - started) / 1000);
  if (done.status === 0) {
    console.log(`  ok   ${seconds}s  ${step.cmd}`);
    return null;
  }
  console.log(`  RED  ${seconds}s  ${step.cmd}`);
  const firstError = output.split("\n").find((l) => /error|FAIL|failed|✗|×/i.test(l)) || output.trim().split("\n").pop() || `exit ${done.status}`;
  return firstError.trim().slice(0, 200);
}

function main() {
  const dirty = git(["status", "--porcelain", "--", ...SHIFTED_FILES]).trim();
  if (dirty) die(`the port shift (or other edits) is still applied in the worktree; run \`stack.py ${slug || "<slug>"} down\` first:\n${dirty}`);
  git(["fetch", "-q", "origin", "main"]);
  const mergeBase = git(["merge-base", base, "HEAD"]).trim();
  const files = git(["diff", "--name-only", mergeBase]).split("\n").filter(Boolean);
  const filters = parseFilters(fs.readFileSync(path.join(cwd, ".github/workflows/ci.yml"), "utf8"));
  const areas = areasFor(files, filters);
  const steps = [{ cmd: "pnpm install --frozen-lockfile" }];
  for (const area of Object.keys(AREA_COMMANDS)) if (areas[area]) steps.push(...AREA_COMMANDS[area].map((s) => ({ ...s, area })));
  const extraCmds = new Set();
  for (const file of files) for (const extra of EXTRAS) {
    const m = file.match(extra.match);
    if (m) extraCmds.add(extra.cmd(m));
  }
  for (const cmd of extraCmds) steps.push({ cmd, area: "mockups" });

  console.log(`GATE ${slug || cwd} · ${files.length} files since ${base} · areas: ${Object.keys(areas).join(", ") || "none"}${areas.images ? " (images: built by CI only)" : ""}`);
  for (const [area, matched] of Object.entries(areas)) console.log(`  ${area}: ${matched.slice(0, 4).join(", ")}${matched.length > 4 ? ` +${matched.length - 4}` : ""}`);
  if (dryRun) {
    for (const s of steps) console.log(`  would run${s.heavy ? " (locked)" : ""}: ${s.cmd}`);
    return;
  }
  fs.writeFileSync(logFile, `gate ${new Date().toISOString()} ${cwd}\n`);
  let locked = false;
  process.on("exit", releaseLock);
  for (const step of steps) {
    if (step.heavy && !locked) {
      acquireLock(step.cmd);
      locked = true;
    }
    const error = runCommand(step);
    if (error) {
      console.log(`RED · ${step.cmd} · ${error}`);
      console.log(`log: ${logFile}`);
      process.exit(1);
    }
  }
  console.log(`GREEN · ${steps.length} commands · areas ${Object.keys(areas).join(", ") || "none"} · log ${logFile}`);
}

main();
