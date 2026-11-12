#!/usr/bin/env node
// State helper for the local delivery workflow. One short command per change so the
// orchestrator never rewrites state.json by hand. See ../README.md for the schema.

const fs = require("node:fs");
const path = require("node:path");

const MAX_ATTEMPTS = 3;
const [feature, command, ...args] = process.argv.slice(2);

function usage(message) {
  if (message) console.error(message);
  console.error(
    [
      "usage: node .claude/workflow/state.js <feature> <command> [args]",
      "  show",
      "  next",
      "  set <ticket> <status|commit|size> <value>",
      "  fail <ticket> <one-line reason>",
      "  pause <ticket> <reason>",
      "  resume",
      "  manual <epic> pass|fail|clear [what the person observed]",
      "  pr <url>",
      "  worktree <absolute path>",
      "  slot <1-9|auto>            the feature's port slot (every port = base + slot*100)",
      "  ports [--json]             the ports and volume names of the feature's slot",
      "  close                      mark the feature closed (after /close-issue)",
    ].join("\n"),
  );
  process.exit(1);
}

if (!feature || !command) usage();

const file = path.join(__dirname, "features", feature, "state.json");
if (!fs.existsSync(file)) usage(`no state file at ${file}`);
const state = JSON.parse(fs.readFileSync(file, "utf8"));

const TICKET_STATUSES = ["todo", "in_progress", "implemented", "validating", "done", "failed", "blocked"];

// Slot 0 is the main checkout on the apphost's own ports. A feature worktree takes a slot 1-9 and every
// fixed port of its stack moves by slot*100, so two features never share a port, a database or a volume.
const BASE_PORTS = {
  web: 5174,
  titration: 5162,
  ingest: 5163,
  mcp: 5160,
  hfs: 5170,
  hie: 5171,
  cds: 5172,
  assistant: 3000,
  storybook: 6006,
  postgres: 5432,
  sqlserver: 1433,
  registry: 8792,
  dashboard: 17040,
  "dashboard-http": 15194,
  otlp: 21232,
  "resource-service": 22191,
};
const VOLUMES = ["postgres", "hfs", "hie", "cds"];

function slotPorts(slot, slug) {
  const ports = Object.fromEntries(Object.entries(BASE_PORTS).map(([name, base]) => [name, base + slot * 100]));
  const volumes = Object.fromEntries(
    VOLUMES.map((v) => [v, slot === 0 ? `titration-${v}-data` : `titration-${v}-data-${slug}`]),
  );
  return { slot, ports, volumes };
}

function usedSlots() {
  const used = new Map();
  const root = path.join(__dirname, "features");
  for (const name of fs.readdirSync(root)) {
    const f = path.join(root, name, "state.json");
    if (!fs.existsSync(f)) continue;
    let other;
    try {
      other = JSON.parse(fs.readFileSync(f, "utf8"));
    } catch {
      continue;
    }
    if (other.feature === state.feature || !other.slot || other.closed) continue;
    if (other.worktree && !fs.existsSync(other.worktree)) continue;
    used.set(other.slot, other.feature);
  }
  return used;
}

function save() {
  fs.writeFileSync(file, JSON.stringify(state, null, 2) + "\n");
}

function findTicket(id) {
  for (const epic of state.epics) {
    for (const ticket of epic.tickets) {
      if (`${epic.id}/${ticket.id}` === id) return { epic, ticket };
    }
  }
  usage(`unknown ticket ${id}; ids look like 01-epic/02-ticket`);
}

function findEpic(id) {
  const epic = state.epics.find((e) => e.id === id);
  if (!epic) usage(`unknown epic ${id}`);
  return epic;
}

function refreshEpicStatus(epic) {
  const statuses = epic.tickets.map((t) => t.status);
  if (statuses.every((s) => s === "done")) epic.status = "done";
  else if (statuses.every((s) => s === "todo")) epic.status = "todo";
  else epic.status = "in_progress";
}

function isDone(id) {
  const { ticket } = findTicket(id);
  return ticket.status === "done" || ticket.status === "implemented" || ticket.status === "validating";
}

function nextTicket() {
  if (state.paused) return `PAUSED ${state.paused.ticket}: ${state.paused.reason}`;
  for (const epic of state.epics) {
    for (const ticket of epic.tickets) {
      const id = `${epic.id}/${ticket.id}`;
      if (ticket.status === "blocked") return `BLOCKED ${id}: ${ticket.last_failure ?? "no reason recorded"}`;
      if (["done", "implemented", "validating"].includes(ticket.status)) continue;
      const ready = (ticket.depends_on ?? []).every(isDone);
      if (ready) return id;
    }
  }
  // Every ticket is implemented (and committed); the ones not yet validated go to the validators together.
  const pending = state.epics.flatMap((epic) =>
    epic.tickets.filter((t) => t.status !== "done").map((t) => `${epic.id}/${t.id}`),
  );
  if (pending.length) return `VALIDATE ${pending.join(" ")}`;
  return "DONE";
}

function show() {
  const lines = [
    `${state.feature} · ${state.title} · branch ${state.branch} · pr ${state.pr ?? "none"}`,
    `worktree ${state.worktree ?? "none (main checkout)"}`,
    `slot ${state.slot ?? 0}${state.closed ? ` · closed ${state.closed}` : ""}`,
  ];
  if (state.slot) {
    const { ports, volumes } = slotPorts(state.slot, state.feature);
    lines.push(
      `ports web ${ports.web} · titration ${ports.titration} · ingest ${ports.ingest} · mcp ${ports.mcp} · assistant ${ports.assistant} · hfs ${ports.hfs} · postgres ${ports.postgres} (full list: ports)`,
    );
    lines.push(`volumes ${Object.values(volumes).join(" ")}`);
  }
  if (state.paused) lines.push(`PAUSED at ${state.paused.ticket}: ${state.paused.reason}`);
  for (const epic of state.epics) {
    lines.push(`${epic.id} [${epic.status}] manual=${epic.manual ?? "-"}`);
    for (const t of epic.tickets) {
      const extra = [
        t.attempts ? `attempts=${t.attempts}` : null,
        t.commit ? `commit=${t.commit}` : null,
        t.last_failure ? `last="${t.last_failure}"` : null,
      ]
        .filter(Boolean)
        .join(" ");
      lines.push(`  ${t.id} ${t.size} [${t.status}] ${extra}`.trimEnd());
    }
  }
  console.log(lines.join("\n"));
}

switch (command) {
  case "show":
    show();
    break;

  case "next":
    console.log(nextTicket());
    break;

  case "set": {
    const [id, field, value] = args;
    if (!id || !field || value === undefined) usage("set needs <ticket> <field> <value>");
    const { epic, ticket } = findTicket(id);
    if (field === "status") {
      if (!TICKET_STATUSES.includes(value)) usage(`status must be one of ${TICKET_STATUSES.join(", ")}`);
      ticket.status = value;
      if (value === "done") ticket.last_failure = null;
      refreshEpicStatus(epic);
    } else if (field === "commit") {
      ticket.commit = value;
    } else if (field === "size") {
      if (!["S", "M", "L"].includes(value)) usage("size must be S, M or L");
      ticket.size = value;
    } else {
      usage(`unknown field ${field}`);
    }
    save();
    console.log(`${id} ${field}=${value}`);
    break;
  }

  case "fail": {
    const [id, ...reason] = args;
    if (!id || reason.length === 0) usage("fail needs <ticket> <reason>");
    const { epic, ticket } = findTicket(id);
    ticket.attempts += 1;
    ticket.last_failure = reason.join(" ");
    if (ticket.attempts >= MAX_ATTEMPTS) {
      ticket.status = "blocked";
      state.paused = { ticket: id, reason: `${MAX_ATTEMPTS} failed attempts: ${ticket.last_failure}` };
    } else {
      ticket.status = "failed";
    }
    refreshEpicStatus(epic);
    save();
    console.log(`${id} attempts=${ticket.attempts} status=${ticket.status}`);
    break;
  }

  case "pause": {
    const [id, ...reason] = args;
    if (!id || reason.length === 0) usage("pause needs <ticket> <reason>");
    findTicket(id);
    state.paused = { ticket: id, reason: reason.join(" ") };
    save();
    console.log(`paused at ${id}`);
    break;
  }

  case "resume": {
    if (state.paused) {
      const { epic, ticket } = findTicket(state.paused.ticket);
      if (ticket.status === "blocked") {
        ticket.status = "failed";
        ticket.attempts = 0;
      }
      refreshEpicStatus(epic);
    }
    state.paused = null;
    save();
    console.log("resumed");
    break;
  }

  case "manual": {
    const [id, verdict, ...observed] = args;
    if (!id || !["pass", "fail", "clear"].includes(verdict)) usage("manual needs <epic> pass|fail|clear [observed]");
    const epic = findEpic(id);
    epic.manual = verdict === "clear" ? null : verdict;
    if (verdict === "fail") {
      const reason = observed.length ? `manual validation failed: ${observed.join(" ")}` : "manual validation failed";
      for (const t of epic.tickets) {
        t.status = "failed";
        t.attempts = 0;
        t.last_failure = reason;
      }
      refreshEpicStatus(epic);
    }
    save();
    console.log(`${id} manual=${epic.manual ?? "-"}`);
    break;
  }

  case "pr": {
    const [url] = args;
    if (!url) usage("pr needs <url>");
    state.pr = url;
    save();
    console.log(`pr=${url}`);
    break;
  }

  case "worktree": {
    const [worktree] = args;
    if (!worktree) usage("worktree needs <absolute path>");
    state.worktree = worktree.replace(/\\/g, "/");
    save();
    console.log(`worktree=${state.worktree}`);
    break;
  }

  case "slot": {
    const [value] = args;
    if (!value) usage("slot needs <1-9|auto>");
    const used = usedSlots();
    let slot;
    if (value === "auto") {
      slot = [1, 2, 3, 4, 5, 6, 7, 8, 9].find((n) => !used.has(n));
      if (!slot) usage("every slot 1-9 is taken; close a feature first (/close-issue)");
    } else {
      slot = Number(value);
      if (!Number.isInteger(slot) || slot < 1 || slot > 9) usage("slot must be 1-9 or auto");
      if (used.has(slot)) usage(`slot ${slot} belongs to ${used.get(slot)}`);
    }
    state.slot = slot;
    save();
    console.log(`slot=${slot}`);
    break;
  }

  case "ports": {
    const info = slotPorts(state.slot ?? 0, state.feature);
    if (args[0] === "--json") {
      console.log(JSON.stringify({ feature: state.feature, worktree: state.worktree, ...info }));
    } else {
      console.log(`slot ${info.slot}`);
      for (const [name, port] of Object.entries(info.ports)) console.log(`${name} ${port}`);
      for (const [name, volume] of Object.entries(info.volumes)) console.log(`volume-${name} ${volume}`);
    }
    break;
  }

  case "close": {
    state.closed = new Date().toISOString().slice(0, 10);
    save();
    console.log(`closed=${state.closed}`);
    break;
  }

  default:
    usage(`unknown command ${command}`);
}
