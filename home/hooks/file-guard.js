#!/usr/bin/env node
'use strict';
/*
 * file-guard.js v2 (2026-09-10) — PreToolUse hook for Claude Code.
 *
 * Goal: protect the data on this machine, not slow down work inside a project.
 * Runs on every Bash / PowerShell / Edit / Write / MultiEdit / NotebookEdit call
 * (main agent AND subagents, every permission mode) and decides WITHOUT the model
 * in three tiers:
 *
 *   DENY  - write / move / delete OUTSIDE the scope. Scope = the git repo of the
 *           session cwd + workspaceRoots + tempRoots + writableRoots (config).
 *         - read-only paths (this hook, settings.json, ~/.ssh, ...), .git, secrets.
 *         - catastrophic targets (~, C:\, *, .) and disk / registry / boot ops.
 *         - git push to a protected branch (main/master), git push --force,
 *           gh pr merge, history rewriting (filter-branch, reflog expire, ...).
 *   ASK   - recursive delete of a NON-ephemeral directory inside the scope.
 *         - deleting data files / data dirs (askGlobs / askDirNames).
 *         - unverifiable deletes (find -delete, xargs rm, rm -rf $VAR, pipelines).
 *         - git reset --hard, checkout ., restore ., clean, stash drop/clear,
 *           branch -D, worktree remove/prune; docker volume deletion; gh close/delete.
 *   allow - everything else, silently (no output = normal permission flow):
 *           rebase, stash, amend, commit, push to feature branches, cargo clean,
 *           rm -rf target/node_modules, deleting files inside the repo, kill, ...
 *
 * Config: file-guard.config.json next to this file. A project MAY add deny/ask
 * entries in <repo>/.claude/file-guard.json (never remove them).
 * Pause: create ~/.claude/hooks/file-guard.off by hand.
 * Tests: node file-guard.test.js
 *
 * Output contract (PreToolUse): JSON with permissionDecision "deny" blocks the
 * tool, "ask" forces the permission prompt even in auto mode. No output = allow.
 */

const fs = require('fs');
const path = require('path');
const os = require('os');
const cp = require('child_process');

const HOME = os.homedir();
const HOOK_DIR = __dirname;
const CONFIG_FILE = path.join(HOOK_DIR, 'file-guard.config.json');
const LOG_FILE = path.join(HOOK_DIR, 'file-guard.log');
const OFF_FILE = path.join(HOOK_DIR, 'file-guard.off');

// ---------------------------------------------------------------- utilities

function log(obj) {
  try {
    fs.appendFileSync(LOG_FILE, JSON.stringify({ t: new Date().toISOString(), ...obj }) + '\n');
  } catch (_) { /* logging must never break the hook */ }
}

function expandEnv(p) {
  if (typeof p !== 'string') return p;
  let s = p;
  const env = process.env;
  const local = env.LOCALAPPDATA || path.join(HOME, 'AppData', 'Local');
  const temp = env.TEMP || env.TMP || path.join(local, 'Temp');
  const map = [
    [/%USERPROFILE%/gi, HOME], [/%HOMEPATH%/gi, HOME], [/%LOCALAPPDATA%/gi, local],
    [/%APPDATA%/gi, env.APPDATA || path.join(HOME, 'AppData', 'Roaming')],
    [/%TEMP%/gi, temp], [/%TMP%/gi, temp],
    [/\$\{?env:USERPROFILE\}?/gi, HOME], [/\$\{?env:HOMEPATH\}?/gi, HOME],
    [/\$\{?env:LOCALAPPDATA\}?/gi, local], [/\$\{?env:TEMP\}?/gi, temp], [/\$\{?env:TMP\}?/gi, temp],
    [/\$\{?HOME\}?/g, HOME], [/\$\{?USERPROFILE\}?/g, HOME], [/\$\{?TMPDIR\}?/g, temp],
    [/\$\{?TEMP\}?/g, temp], [/\$\{?TMP\}?/g, temp],
  ];
  for (const [re, v] of map) s = s.replace(re, v);
  if (s === '~' || s.startsWith('~/') || s.startsWith('~\\')) s = HOME + s.slice(1);
  // Git-Bash style drive paths: /c/Users/... -> C:/Users/...
  const m = /^\/([a-zA-Z])(\/|$)/.exec(s);
  if (m) s = m[1].toUpperCase() + ':/' + s.slice(3);
  // Git-Bash /tmp -> %TEMP%
  if (s === '/tmp' || s.startsWith('/tmp/')) s = temp + s.slice(4);
  return s;
}

function normPath(p, base) {
  let s = expandEnv(String(p).trim());
  if (!s) return '';
  if (!path.isAbsolute(s) && !/^[a-zA-Z]:/.test(s) && !s.startsWith('/')) {
    s = path.join(base || process.cwd(), s);
  }
  s = path.resolve(s).replace(/\\/g, '/');
  if (s.length > 3) s = s.replace(/\/+$/, '');
  return s.toLowerCase();
}

function isUnder(child, parent) {
  if (!child || !parent) return false;
  return child === parent || child.startsWith(parent.endsWith('/') ? parent : parent + '/');
}

function hasUnresolvedVar(s) {
  // $var / ${var} / $(cmd) / `cmd` / %var% left after expansion
  return /\$[A-Za-z_{(]|`|%[^%\s]+%/.test(s);
}

function globToRegex(glob) {
  const esc = glob.replace(/[.+^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*').replace(/\?/g, '.');
  return new RegExp('^' + esc + '$', 'i');
}

function basename(p) {
  return p.split('/').filter(Boolean).pop() || p;
}

function uniq(arr) { return Array.from(new Set(arr)); }

// Decisions: null = allow, { level: 'ask' | 'deny', reason }
const DENY = (reason) => ({ level: 'deny', reason });
const ASK = (reason) => ({ level: 'ask', reason });
const RANK = { ask: 1, deny: 2 };
function worst(a, b) {
  if (!a) return b || null;
  if (!b) return a;
  return RANK[b.level] > RANK[a.level] ? b : a;
}

// ------------------------------------------------------------------- config

const DEFAULT_CONFIG = {
  workspaceRoots: [],
  writableRoots: ['~/.claude/projects', '~/.claude/CLAUDE.md', '~/.claude/skills', '~/.claude/agents', '~/.claude-copiar'],
  tempRoots: ['%LOCALAPPDATA%/Temp', '%TEMP%', '/tmp'],
  readOnlyPaths: ['~/.claude/settings.json', '~/.claude/settings.local.json', '~/.claude/hooks',
    '~/.claude/.credentials.json', '~/.ssh', '~/.gnupg', '~/.aws', '~/.kube', '~/.azure'],
  noDeletePaths: ['~/Documents', '~/Desktop', '~/Pictures', '~/Videos', '~/Music', '~/OneDrive',
    '~/Downloads', '~/3D Objects', '~/Contacts', '~/Favorites', '~/Links', '~/Saved Games', '~/Searches'],
  ephemeralDirNames: ['node_modules', 'dist', 'build', 'out', 'bin', 'obj', '.next', '.nuxt', '.cache',
    '.turbo', '.parcel-cache', '__pycache__', '.pytest_cache', '.mypy_cache', '.ruff_cache', 'target',
    'coverage', '.nyc_output', 'tmp', 'temp', '.tmp', '.playwright-mcp', 'playwright-report',
    'test-results', '.angular', '.svelte-kit', '.vite', 'TestResults', '.gradle', '.dart_tool'],
  denyDirNames: ['.git', '.ssh', '.gnupg'],
  denyGlobs: ['.env', '.env.*', '*.pem', '*.key', '*.pfx', '*.p12', '*.kdbx', '*.ppk'],
  askDirNames: ['backup', 'backups', 'bak'],
  askGlobs: ['*.dump', '*.bak', '*.backup', '*.sqlite', '*.sqlite3', '*.db'],
  protectedBranches: ['main', 'master'],
  dockerVolumeDeletion: 'ask',
  nonEphemeralRecursiveDelete: 'ask',
};

function levelOf(v, fallback) {
  return v === 'deny' || v === 'ask' || v === 'allow' ? v : fallback;
}

function loadConfig(projectRoot, opts) {
  opts = opts || {};
  let cfg = JSON.parse(JSON.stringify(DEFAULT_CONFIG));
  try {
    if (fs.existsSync(CONFIG_FILE)) {
      const user = JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8'));
      cfg = { ...cfg, ...user };
    }
  } catch (e) { log({ level: 'error', msg: 'bad global config, using defaults', err: String(e) }); }

  cfg.projectProtectedPaths = [];
  // Per-project overlay: may only ADD protections (legacy key names accepted).
  if (!opts.ignoreProjectOverlay) {
    try {
      const overlay = path.join(projectRoot, '.claude', 'file-guard.json');
      if (fs.existsSync(overlay)) {
        const o = JSON.parse(fs.readFileSync(overlay, 'utf8'));
        for (const p of o.protectedPaths || []) cfg.projectProtectedPaths.push(normPath(p, projectRoot));
        cfg.denyDirNames = uniq([...cfg.denyDirNames, ...(o.denyDirNames || o.protectedDirNames || [])]);
        cfg.denyGlobs = uniq([...cfg.denyGlobs, ...(o.denyGlobs || o.protectedGlobs || [])]);
        cfg.askDirNames = uniq([...cfg.askDirNames, ...(o.askDirNames || [])]);
        cfg.askGlobs = uniq([...cfg.askGlobs, ...(o.askGlobs || [])]);
        if (o.denyAllRecursiveDeletes === true) cfg.nonEphemeralRecursiveDelete = 'deny';
        if (o.dockerVolumeDeletion === 'deny' || o.denyDockerVolumeDeletion === true) cfg.dockerVolumeDeletion = 'deny';
      }
    } catch (e) { log({ level: 'error', msg: 'bad project overlay (ignored)', err: String(e) }); }
  }

  cfg.dockerVolumeDeletion = levelOf(cfg.dockerVolumeDeletion, 'ask');
  cfg.nonEphemeralRecursiveDelete = levelOf(cfg.nonEphemeralRecursiveDelete, 'ask');
  cfg.ephemeralSet = new Set(cfg.ephemeralDirNames.map(s => s.toLowerCase()));
  cfg.denyDirSet = new Set(cfg.denyDirNames.map(s => s.toLowerCase()));
  cfg.askDirSet = new Set(cfg.askDirNames.map(s => s.toLowerCase()));
  cfg.denyGlobRes = cfg.denyGlobs.map(globToRegex);
  cfg.askGlobRes = cfg.askGlobs.map(globToRegex);
  cfg.tempRootsN = cfg.tempRoots.map(p => normPath(p, HOME));
  cfg.readOnlyN = cfg.readOnlyPaths.map(p => normPath(p, HOME));
  cfg.noDeleteN = cfg.noDeletePaths.map(p => normPath(p, HOME));
  cfg.workspaceRootsN = (cfg.workspaceRoots || []).map(p => normPath(p, HOME));
  cfg.writableRootsN = (cfg.writableRoots || []).map(p => normPath(p, HOME));
  cfg.protectedBranchSet = new Set((cfg.protectedBranches || []).map(s => s.toLowerCase()));
  return cfg;
}

// Session repo root: the git toplevel of the session cwd (worktree-aware); cwd otherwise.
function sessionRoot(cwd) {
  try {
    const out = cp.execFileSync('git', ['rev-parse', '--show-toplevel'], { cwd, timeout: 3000, stdio: ['ignore', 'pipe', 'ignore'] });
    const s = String(out).trim();
    if (s) return normPath(s);
  } catch (_) { /* not a repo */ }
  return normPath(cwd);
}

function currentBranch(cwd) {
  try {
    const out = cp.execFileSync('git', ['symbolic-ref', '--short', '-q', 'HEAD'], { cwd, timeout: 3000, stdio: ['ignore', 'pipe', 'ignore'] });
    return String(out).trim() || 'HEAD';
  } catch (_) { return 'HEAD'; }
}

function inScope(resolved, ctx) {
  return ctx.scopeRoots.some(r => isUnder(resolved, r));
}

function inTemp(resolved, ctx) {
  return ctx.cfg.tempRootsN.some(r => isUnder(resolved, r) && resolved !== r);
}

// --------------------------------------------------------------- tokenizer

// Remove heredoc bodies (<<EOF ... EOF) so commit messages and file contents are
// never analyzed as commands. Returns { text, bodies }.
function extractHeredocs(cmd) {
  const lines = cmd.split(/\r?\n/);
  const out = [], bodies = [];
  const re = /<<-?\s*(['"]?)([A-Za-z_][A-Za-z0-9_]*)\1/g;
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    const terms = [];
    let m;
    while ((m = re.exec(line)) !== null) terms.push(m[2]);
    out.push(line);
    for (const term of terms) {
      const body = [];
      let j = i + 1;
      while (j < lines.length && lines[j].replace(/^\t+/, '') !== term) { body.push(lines[j]); j++; }
      bodies.push(body.join('\n'));
      i = j; // skip body and terminator
    }
  }
  return { text: out.join('\n'), bodies };
}

// Replace the contents of quoted strings with nothing so regexes over the
// command text never fire on prose (commit messages, echo, grep patterns).
// Inside double quotes only \" \\ \$ and \` are escapes (bash). A backslash before
// anything else is literal, so Windows paths like "C:\Users\x" survive intact.
function isEscape(text, i) {
  return text[i] === '\\' && i + 1 < text.length && /["\\$`]/.test(text[i + 1]);
}

function stripQuotes(text) {
  let out = '', q = null;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (q === '"' && isEscape(text, i)) { i++; continue; }
      if (c === q) { q = null; out += c; }
      continue;
    }
    if (c === '"' || c === "'") { q = c; out += c; continue; }
    out += c;
  }
  return out;
}

// Split a command line into pipeline segments, honoring quotes.
// Returns [{ text, op }] where op is the operator that preceded the segment.
function splitSegments(cmd) {
  const segs = [];
  let cur = '', q = null, i = 0, op = '';
  const push = (nextOp) => { if (cur.trim()) segs.push({ text: cur.trim(), op }); cur = ''; op = nextOp; };
  while (i < cmd.length) {
    const c = cmd[i], n = cmd[i + 1];
    if (q) {
      cur += c;
      if (q === '"' && isEscape(cmd, i)) { cur += n; i += 2; continue; }
      if (c === q) q = null;
      i++; continue;
    }
    if (c === '"' || c === "'") { q = c; cur += c; i++; continue; }
    if (c === '\n' || c === '\r') { push(';'); i++; continue; }
    if (c === ';') { push(';'); i++; continue; }
    if (c === '&' && n === '&') { push('&&'); i += 2; continue; }
    if (c === '|' && n === '|') { push('||'); i += 2; continue; }
    if (c === '|') { push('|'); i++; continue; }
    if (c === '&') { push('&'); i++; continue; }
    cur += c; i++;
  }
  push('');
  return segs;
}

// Tokenize one segment into words, stripping quotes but remembering them.
function tokenize(seg) {
  const toks = [];
  let cur = '', q = null, had = false, quoted = false;
  for (let i = 0; i < seg.length; i++) {
    const c = seg[i];
    if (q) {
      if (q === '"' && isEscape(seg, i)) { cur += seg[++i]; continue; }
      if (c === q) { q = null; continue; }
      cur += c; continue;
    }
    if (c === '"' || c === "'") { q = c; had = true; quoted = true; continue; }
    if (/\s/.test(c)) { if (had || cur) toks.push({ v: cur, quoted }); cur = ''; had = false; quoted = false; continue; }
    if (c === '\\' && i + 1 < seg.length && /\s/.test(seg[i + 1])) { cur += seg[++i]; had = true; continue; }
    cur += c; had = true;
  }
  if (had || cur) toks.push({ v: cur, quoted });
  return toks;
}

function cmdName(tok) {
  let v = tok.toLowerCase().replace(/^(\.\/|\.\\)/, '');
  v = v.split(/[\\/]/).pop();
  v = v.replace(/\.(exe|cmd|bat|ps1|com)$/, '');
  return v;
}

// ------------------------------------------------------------ path checks

const CATASTROPHIC = new Set(['*', '.', '..', './*', '.\\*', '*.*', '~', '~/', '/', '/*', '$home', '.\\', './']);

function isCatastrophic(raw) {
  const r = raw.trim().toLowerCase();
  if (CATASTROPHIC.has(r)) return true;
  if (/^[a-z]:[\\/]?\*?$/.test(r)) return true;          // C:\  C:/  C:\*
  if (/^\/[a-z]\/?$/.test(r)) return true;                // /c  /c/
  if (/^\/(users|home|windows|program files( \(x86\))?|programdata)\/?$/.test(r)) return true;
  return false;
}

// Classify a target path. kind: 'recursive' | 'file' | 'move' | 'recycle' | 'write'
function checkTarget(raw, ctx, kind) {
  const cfg = ctx.cfg;
  const isWrite = kind === 'write';
  if (isCatastrophic(raw)) return isWrite ? null : DENY(`objetivo catastrofico "${raw}"`);
  if (hasUnresolvedVar(expandEnv(raw))) {
    if (kind === 'recursive') return ASK(`borrado recursivo con variable no verificable "${raw}"`);
    return null; // single-file delete / write with a variable: cannot be catastrophic on its own
  }
  const t = raw.replace(/[\\/]\*{1,2}$/, '');                // dir/*  dir/** -> dir
  const resolved = normPath(t, ctx.cwd);
  const home = normPath(HOME);
  if (!isWrite && (resolved === home || /^[a-z]:$/.test(resolved) || resolved === '/')) return DENY(`objetivo catastrofico "${raw}"`);

  for (const ro of cfg.readOnlyN) {
    if (isUnder(resolved, ro)) return DENY(`ruta protegida (solo lectura) "${raw}"`);
    if (!isWrite && isUnder(ro, resolved)) return DENY(`ruta protegida (solo lectura) "${raw}"`);
  }
  if (inTemp(resolved, ctx)) return null;                   // scratch space: anything goes

  if (!inScope(resolved, ctx)) {
    if (kind === 'recycle') return ASK(`enviar a Papelera fuera del ambito del proyecto "${raw}"`);
    return DENY(`fuera del ambito del proyecto (${isWrite ? 'escritura' : 'borrado/movimiento'}) "${raw}"`);
  }
  for (const pp of cfg.projectProtectedPaths) if (isUnder(resolved, pp) || (!isWrite && isUnder(pp, resolved))) return DENY(`ruta protegida por el proyecto "${raw}"`);

  const parts = resolved.split('/').filter(Boolean);
  for (const part of parts) if (cfg.denyDirSet.has(part)) return DENY(`contiene directorio protegido "${part}" ("${raw}")`);
  if (isWrite) return null;                                 // writes inside the scope are free

  if (kind !== 'recycle') {
    for (const nd of cfg.noDeleteN) if (isUnder(resolved, nd) || isUnder(nd, resolved)) return DENY(`carpeta personal protegida "${raw}"`);
  }
  const base = basename(resolved);
  const rawBase = basename(raw.replace(/\\/g, '/')).toLowerCase();
  for (const re of cfg.denyGlobRes) if (re.test(base) || re.test(rawBase)) return DENY(`archivo protegido "${raw}"`);
  if (kind === 'recycle') return null;

  // Deleting the project itself (session root or any workspace root)
  if (resolved === ctx.root || cfg.workspaceRootsN.some(r => r === resolved) || cfg.workspaceRootsN.some(r => isUnder(r, resolved))) {
    return DENY(`borrado del propio proyecto / workspace ("${raw}")`);
  }
  // Ephemeral build dirs (target, node_modules, ...): always fine inside the scope
  const rel = parts.slice();
  if (rel.some(p => cfg.ephemeralSet.has(p))) return null;

  for (const part of parts) if (cfg.askDirSet.has(part)) return ASK(`borrar dentro de "${part}" ("${raw}")`);
  for (const re of cfg.askGlobRes) if (re.test(base) || re.test(rawBase)) return ASK(`borrar archivo de datos "${raw}"`);

  if (kind === 'recursive') {
    const lvl = cfg.nonEphemeralRecursiveDelete;
    if (lvl === 'allow') return null;
    const d = { level: lvl, reason: `borrado recursivo de "${raw}" (no es un directorio efimero como target/, node_modules/, dist/)` };
    return d;
  }
  return null;
}

// Any path-looking token in argv that resolves outside the scope (or into read-only).
function outOfScopePath(argv, ctx) {
  for (const a of argv) {
    if (a.startsWith('-') || !looksLikePath(a) || hasUnresolvedVar(expandEnv(a))) continue;
    const r = normPath(a, ctx.cwd);
    if (ctx.cfg.readOnlyN.some(ro => isUnder(r, ro))) return a;
    if (!inScope(r, ctx) && !inTemp(r, ctx)) return a;
  }
  return null;
}

// ------------------------------------------------------- command analyzers

// Commands that WRITE to the paths they receive (scope + read-only checks apply).
const WRITERS = new Set(['touch', 'truncate', 'tee', 'mkdir', 'md', 'ln', 'chmod', 'chown', 'attrib', 'icacls', 'takeown',
  'set-content', 'sc', 'add-content', 'ac', 'clear-content', 'clc', 'out-file', 'new-item', 'ni', 'set-itemproperty', 'sp',
  'set-acl', 'expand-archive', 'unzip', 'cp', 'copy', 'xcopy', 'copy-item', 'cpi', 'robocopy', 'rsync']);
const CONTENT_DESTROYERS = new Set(['truncate', 'clear-content', 'clc']);

function looksLikePath(tok) {
  return /[\\/]/.test(tok) || /^~/.test(tok) || /^%[^%]+%/.test(tok) || /^\$\{?(env:)?(HOME|USERPROFILE|LOCALAPPDATA|APPDATA|TEMP|TMP)/i.test(tok) || /^[a-zA-Z]:$/.test(tok);
}

// Deny-always regexes over the quote-stripped command text (any shell, any nesting).
const ALWAYS_DENY = [
  [/(?<![-\w.$:\/\\])format(\.com|\.exe)?\s+(\/\S+\s+)*[a-z]:(\s|$)/i, 'operacion de disco/particion (format <unidad>)'],
  [/\b(diskpart|clear-disk|initialize-disk|remove-partition|format-volume|mkfs(\.\w+)?|wipefs)\b/i, 'operacion de disco/particion'],
  [/\bdd\b[^|;&]*\bof=\/dev\//i, 'escritura directa a dispositivo'],
  [/\bcipher(\.exe)?\s+\/w/i, 'borrado seguro de disco (cipher /w)'],
  [/\b(vssadmin|wbadmin)\b[^|;&]*\bdelete\b/i, 'borrado de shadow copies / backups de Windows'],
  [/\bwmic\b[^|;&]*shadowcopy[^|;&]*delete/i, 'borrado de shadow copies'],
  [/\bclear-recyclebin\b/i, 'vaciado de la Papelera'],
  [/\bbcdedit\b/i, 'modificacion del arranque'],
  [/\breg(\.exe)?\s+delete\b/i, 'borrado de registro'],
  [/remove-item[^|;&]*\bhk(lm|cu):/i, 'borrado de registro'],
  [/\b(invoke-expression|iex)\b/i, 'Invoke-Expression (comando no inspeccionable)'],
  [/\b(powershell|pwsh)(\.exe)?\b[^|;&]*\s-(e|ec|en|enc|enco|encod|encode|encoded|encodedc|encodedcommand)\s/i, 'PowerShell -EncodedCommand (no inspeccionable)'],
  [/\bgit\s+(-\S+\s+)*filter-(branch|repo)\b/i, 'reescritura de historia (filter-branch/filter-repo)'],
  [/\bgit\s+(-\S+\s+)*reflog\s+(expire|delete)\b/i, 'git reflog expire/delete'],
  [/\bgit\s+(-\S+\s+)*gc\b[^|;&]*--prune/i, 'git gc --prune'],
  [/\bgit\s+(-\S+\s+)*update-ref\s+-d\b/i, 'git update-ref -d'],
];

// Ask regexes over the quote-stripped command text.
const ALWAYS_ASK = [
  [/\[(system\.)?io\.(directory|file)\]::delete\s*\(/i, 'borrado via .NET (objetivo no verificable)'],
  [/\.delete\s*\(\s*\$?true\s*\)/i, 'borrado recursivo via metodo .Delete($true)'],
  [/\bfind\b[^|;&]*\s-delete\b/i, 'find -delete (borrado masivo)'],
  [/\bfind\b[^|;&]*-exec\s+(rm|unlink|shred)\b/i, 'find -exec rm (borrado masivo)'],
  [/\|\s*xargs\b[^|;&]*\b(rm|unlink|shred|remove-item|del)\b/i, 'xargs rm (borrado masivo)'],
  [/\bshred\b/i, 'shred (borrado irrecuperable)'],
  [/\brobocopy\b[^|;&]*\/(mir|purge)\b/i, 'robocopy /MIR o /PURGE (borra el destino)'],
  [/\brsync\b[^|;&]*--delete/i, 'rsync --delete'],
];

// Code-level recursive deletes (node/python/.NET one-liners): checked on the raw
// text only when an interpreter is invoked in the command.
const INTERPRETER = /\b(node|nodejs|deno|bun|python3?|py|ruby|perl|php|pwsh|powershell|dotnet)\b/i;
const CODE_ASK = [
  [/(shutil\.rmtree|os\.removedirs|\brm(dir)?Sync\s*\([^)]*recursive|\.rm\s*\([^)]*recursive|\brimraf(\.sync)?\s*\(|Directory\.Delete\s*\([^)]*,\s*true)/i, 'borrado recursivo desde codigo (node/python/.NET)'],
];

const DOCKER_VOLUME = [
  [/\bdocker(-compose)?\b[^|;&]*\bcompose\b[^|;&]*\bdown\b[^|;&]*(\s-v\b|\s--volumes\b)/i, 'docker compose down -v (borra volumenes/datos)'],
  [/\bdocker-compose\b[^|;&]*\bdown\b[^|;&]*(\s-v\b|\s--volumes\b)/i, 'docker-compose down -v (borra volumenes/datos)'],
  [/\bdocker\b[^|;&]*\bvolume\s+(rm|remove|prune)\b/i, 'docker volume rm/prune'],
  [/\bdocker\b[^|;&]*\bsystem\s+prune\b[^|;&]*--volumes/i, 'docker system prune --volumes'],
];

// ------------------------------------------------------------- git policy

function parseGitArgv(argv) {
  let i = 0, gitCwd = null;
  while (i < argv.length) {
    const a = argv[i];
    if (a === '-C') { gitCwd = argv[i + 1] || null; i += 2; continue; }
    if (a === '-c' || a === '--git-dir' || a === '--work-tree' || a === '--exec-path' || a === '--namespace') { i += 2; continue; }
    if (/^(--git-dir=|--work-tree=|--exec-path=|--namespace=|-C.+)/.test(a) || ['--no-pager', '-p', '--paginate', '--no-optional-locks', '--literal-pathspecs', '--no-replace-objects', '--bare'].includes(a)) { i++; continue; }
    break;
  }
  return { sub: (argv[i] || '').toLowerCase(), rest: argv.slice(i + 1), gitCwd };
}

function branchName(ref) {
  return ref.replace(/^refs\/heads\//, '').toLowerCase();
}

function analyzeGit(argv, ctx) {
  const { sub, rest, gitCwd } = parseGitArgv(argv);
  const opts = rest.filter(a => a.startsWith('-'));
  const pos = rest.filter(a => !a.startsWith('-'));
  const has = (...names) => opts.some(o => names.includes(o));
  const wholeTree = (list) => list.some(a => a === '.' || a === '*' || a === ':/' || a === './');

  switch (sub) {
    case 'push': {
      if (has('--mirror')) return DENY('git push --mirror');
      let forced = has('-f', '--force') || opts.some(o => /^-[a-zA-Z]*f[a-zA-Z]*$/.test(o) && !o.startsWith('--'));
      const lease = has('--force-with-lease') || opts.some(o => o.startsWith('--force-with-lease='));
      const deleting = has('-d', '--delete');
      // positional: [remote] [refspec...]; skip values of -o/--push-option and --repo
      const args = [];
      for (let i = 0; i < rest.length; i++) {
        const a = rest[i];
        if (a === '-o' || a === '--push-option' || a === '--repo' || a === '--receive-pack' || a === '--exec') { i++; continue; }
        if (a.startsWith('-')) continue;
        args.push(a);
      }
      const refspecs = args.slice(1);
      const targets = [];
      const gitDir = gitCwd ? path.resolve(expandEnv(ctx.cwd), expandEnv(gitCwd)) : ctx.cwd;
      const head = () => (ctx.branch !== undefined ? ctx.branch : currentBranch(gitDir));
      if (refspecs.length === 0) targets.push(head());
      let remoteDelete = deleting;
      for (let r of refspecs) {
        if (r.startsWith('+')) { forced = true; r = r.slice(1); }
        const idx = r.indexOf(':');
        if (idx >= 0) {
          const src = r.slice(0, idx), dst = r.slice(idx + 1);
          if (!dst || !src) { remoteDelete = true; if (dst) targets.push(dst); continue; }
          targets.push(dst);
        } else {
          targets.push(r);
        }
      }
      const resolvedTargets = targets.map(t => (t === 'HEAD' ? head() : t)).map(branchName);
      const hit = resolvedTargets.find(t => ctx.cfg.protectedBranchSet.has(t));
      if (hit) return DENY(`git push a rama protegida "${hit}" (usa una rama de trabajo y un PR)`);
      if (forced) return DENY('git push --force (usa --force-with-lease sobre tu rama de trabajo)');
      if (remoteDelete) return ASK('git push --delete (borra una rama remota)');
      void lease;
      return null;
    }
    case 'reset':
      if (has('--hard', '--merge')) return ASK('git reset --hard (descarta cambios sin commitear)');
      return null;
    case 'checkout':
      if (has('-f', '--force')) return ASK('git checkout --force (descarta cambios locales)');
      if (wholeTree(pos)) return ASK('git checkout de todo el arbol (descarta cambios sin commitear)');
      return null;
    case 'restore':
      if (has('--staged', '-S') && !has('--worktree', '-W')) return null;
      if (wholeTree(pos)) return ASK('git restore de todo el arbol (descarta cambios sin commitear)');
      return null;
    case 'clean':
      if (has('-n', '--dry-run') || opts.some(o => /^-[a-zA-Z]*n[a-zA-Z]*$/.test(o) && !o.startsWith('--'))) return null;
      return ASK('git clean (borra archivos no rastreados)');
    case 'stash':
      if (pos[0] === 'drop' || pos[0] === 'clear') return ASK(`git stash ${pos[0]} (descarta stashes)`);
      return null;
    case 'branch':
      if (has('-D') || opts.some(o => /^-[a-zA-Z]*D[a-zA-Z]*$/.test(o) && !o.startsWith('--')) || (has('--delete', '-d') && has('--force', '-f'))) return ASK('git branch -D (borra una rama sin fusionar)');
      return null;
    case 'worktree':
      if (pos[0] === 'remove' || pos[0] === 'prune') return ASK(`git worktree ${pos[0]}`);
      return null;
    case 'filter-branch': case 'filter-repo':
      return DENY('reescritura de historia');
    case 'reflog':
      if (pos[0] === 'expire' || pos[0] === 'delete') return DENY(`git reflog ${pos[0]}`);
      return null;
    case 'gc':
      if (has('--prune') || opts.some(o => o.startsWith('--prune='))) return DENY('git gc --prune');
      return null;
    case 'update-ref':
      if (has('-d', '--delete')) return DENY('git update-ref -d');
      return null;
    default:
      return null;
  }
}

function analyzeGh(argv) {
  const [a, b] = argv.map(s => s.toLowerCase());
  if (a === 'pr' && b === 'merge') return DENY('gh pr merge (el usuario fusiona los PR)');
  if (a === 'pr' && b === 'close') return ASK('gh pr close');
  if (a === 'issue' && (b === 'close' || b === 'delete')) return ASK(`gh issue ${b}`);
  if (a === 'repo' && b === 'delete') return DENY('gh repo delete');
  if (a === 'release' && b === 'delete') return ASK('gh release delete');
  if (a === 'api') {
    const i = argv.findIndex(s => s === '-X' || s === '--method');
    if (i >= 0 && /^delete$/i.test(argv[i + 1] || '')) return ASK('gh api con metodo DELETE');
  }
  return null;
}

// -------------------------------------------------------- shell analyzer

// Redirect targets of a segment: `> file`, `>> file`, `2> file`, `&> file`, `>file`.
function redirectTargets(toks) {
  const out = [];
  for (let i = 0; i < toks.length; i++) {
    const v = toks[i].v;
    if (toks[i].quoted) continue;
    let m;
    if (/^(\d?>>?|&>>?)$/.test(v)) {
      const n = toks[i + 1];
      if (n && !/^&\d$/.test(n.v)) { out.push(n.v); i++; }
      continue;
    }
    if ((m = /^(\d?>>?|&>>?)([^&].*)$/.exec(v)) !== null) out.push(m[2]);
  }
  return out.filter(t => !/^(\/dev\/null|nul)$/i.test(t));
}

// Analyze a shell command. shell: 'bash' | 'powershell' | 'cmd'
function analyzeCommand(cmd, shell, ctx, depth) {
  depth = depth || 0;
  if (depth > 3) return DENY('anidamiento de shells demasiado profundo');

  const { text, bodies } = extractHeredocs(cmd);
  const stripped = stripQuotes(text);
  let decision = null;
  for (const [re, why] of ALWAYS_DENY) if (re.test(stripped)) return DENY(why);
  for (const [re, why] of ALWAYS_ASK) if (re.test(stripped)) decision = worst(decision, ASK(why));
  if (ctx.cfg.dockerVolumeDeletion !== 'allow') {
    for (const [re, why] of DOCKER_VOLUME) if (re.test(stripped)) decision = worst(decision, { level: ctx.cfg.dockerVolumeDeletion, reason: why });
  }
  if (INTERPRETER.test(stripped)) {
    const raw = text + '\n' + bodies.join('\n');
    for (const [re, why] of CODE_ASK) if (re.test(raw)) decision = worst(decision, ASK(why));
  }

  let cwd = ctx.cwd;
  const segs = splitSegments(text);
  for (let si = 0; si < segs.length; si++) {
    const seg = segs[si];
    const toks = tokenize(seg.text);
    if (!toks.length) continue;
    // skip env assignments / sudo / call operators
    let k = 0;
    while (k < toks.length && (/^[A-Za-z_][A-Za-z0-9_]*=/.test(toks[k].v) || ['sudo', '&', 'nohup', 'time', 'exec'].includes(toks[k].v))) k++;
    if (k >= toks.length) continue;
    const name = cmdName(toks[k].v);
    const args = toks.slice(k + 1);
    const argv = args.map(a => a.v);
    const local = { ...ctx, cwd };
    const prev = si > 0 && seg.op === '|' ? tokenize(segs[si - 1].text).map(t => t.v) : [];

    // cd tracking
    if (['cd', 'set-location', 'sl', 'chdir', 'pushd'].includes(name) && argv[0] && !argv[0].startsWith('-')) {
      const target = argv[0];
      if (!hasUnresolvedVar(target)) cwd = path.resolve(expandEnv(cwd), expandEnv(target));
      continue;
    }

    // eval as a command
    if (name === 'eval') return DENY('eval (comando no inspeccionable)');

    // nested shells
    if (['bash', 'sh', 'zsh', 'dash'].includes(name)) {
      const i = argv.indexOf('-c'); if (i >= 0 && argv[i + 1]) { const r = analyzeCommand(argv[i + 1], 'bash', local, depth + 1); decision = worst(decision, r); if (decision && decision.level === 'deny') return decision; }
    }
    if (['powershell', 'pwsh'].includes(name)) {
      const i = argv.findIndex(a => /^-(c|co|com|comm|comma|comman|command)$/i.test(a));
      if (i >= 0 && argv[i + 1]) { const r = analyzeCommand(argv.slice(i + 1).join(' '), 'powershell', local, depth + 1); decision = worst(decision, r); if (decision && decision.level === 'deny') return decision; }
      const f = argv.findIndex(a => /^-(f|fi|fil|file)$/i.test(a));
      if (f >= 0 && /send-torecyclebin\.ps1$/i.test(argv[f + 1] || '')) {
        for (const t of argv.slice(f + 2)) { if (t.startsWith('-')) continue; const r = checkTarget(t, local, 'recycle'); if (r) { decision = worst(decision, { level: r.level, reason: 'enviar a Papelera: ' + r.reason }); if (r.level === 'deny') return decision; } }
      }
    }
    if (name === 'cmd') {
      const i = argv.findIndex(a => /^\/[ck]$/i.test(a)); if (i >= 0) { const r = analyzeCommand(argv.slice(i + 1).join(' '), 'cmd', local, depth + 1); decision = worst(decision, r); if (decision && decision.level === 'deny') return decision; }
    }

    // ---------------- git / gh / docker
    if (name === 'git') { const r = analyzeGit(argv, local); if (r) { decision = worst(decision, r); if (r.level === 'deny') return r; } continue; }
    if (name === 'gh') { const r = analyzeGh(argv); if (r) { decision = worst(decision, r); if (r.level === 'deny') return r; } continue; }

    // ---------------- delete commands
    let del = null; // { recursive, targets, dryRun }
    const isPs = shell === 'powershell';
    if (isPs && ['remove-item', 'ri', 'rm', 'rmdir', 'rd', 'del', 'erase'].includes(name)) {
      del = parsePsRemoveItem(args);
      if (!del.targets.length && seg.op === '|') {
        const oos = outOfScopePath(prev, local);
        if (oos) return DENY(`Remove-Item alimentado por pipeline con ruta fuera del ambito "${oos}"`);
        const prevRecursive = prev.some(a => /^-rec/i.test(a));
        if (del.recursive || prevRecursive) decision = worst(decision, ASK('Remove-Item recursivo alimentado por pipeline (objetivos no verificables)'));
        continue;
      }
    } else if (!isPs && shell !== 'cmd' && name === 'rm') {
      del = parseUnixRm(argv);
    } else if (!isPs && shell !== 'cmd' && name === 'rmdir') {
      del = { recursive: argv.some(a => /^-p$|^--parents$/.test(a)), targets: argv.filter(a => !a.startsWith('-')), dryRun: false };
    } else if (shell === 'cmd' && ['del', 'erase', 'rd', 'rmdir'].includes(name)) {
      del = { recursive: argv.some(a => /^\/s$/i.test(a)) || ['rd', 'rmdir'].includes(name), targets: argv.filter(a => !a.startsWith('/')), dryRun: false };
    } else if (['rimraf', 'trash', 'del-cli'].includes(name) || (name === 'npx' && ['rimraf', 'del-cli'].includes(cmdName(argv[0] || '')))) {
      const t = name === 'npx' ? argv.slice(1) : argv;
      del = { recursive: true, targets: t.filter(a => !a.startsWith('-')), dryRun: false };
    } else if (name === 'unlink') {
      del = { recursive: false, targets: argv.filter(a => !a.startsWith('-')), dryRun: false };
    }
    if (del) {
      if (del.dryRun) continue;
      if (!del.targets.length) {
        if (seg.op === '|') { const oos = outOfScopePath(prev, local); if (oos) return DENY(`borrado alimentado por pipeline con ruta fuera del ambito "${oos}"`); }
        if (del.recursive) decision = worst(decision, ASK('borrado recursivo sin objetivo explicito verificable'));
        continue;
      }
      for (const t of del.targets) {
        const r = checkTarget(t, local, del.recursive ? 'recursive' : 'file');
        if (r) { decision = worst(decision, { level: r.level, reason: (del.recursive ? 'borrado recursivo: ' : 'borrado: ') + r.reason }); if (r.level === 'deny') return decision; }
      }
      continue;
    }

    // ---------------- find / xargs with paths outside the scope
    if (name === 'find' || name === 'xargs') {
      const oos = outOfScopePath(name === 'find' ? argv : prev, local);
      if (oos && /(-delete|-exec\s+(rm|unlink|shred)|\brm\b|remove-item|\bdel\b)/i.test(seg.text)) return DENY(`borrado masivo con ruta fuera del ambito "${oos}"`);
      continue;
    }

    // ---------------- moves / renames
    if (['mv', 'move', 'move-item', 'mi', 'rename-item', 'rni', 'ren', 'rename'].includes(name)) {
      for (const t of argv) { if (t.startsWith('-')) continue; const r = checkTarget(t, local, 'move'); if (r) { decision = worst(decision, { level: r.level, reason: 'mover/renombrar: ' + r.reason }); if (r.level === 'deny') return decision; } }
      continue;
    }

    // ---------------- writers: scope + read-only checks on their path arguments
    const sedInPlace = name === 'sed' && argv.some(a => /^(-i|--in-place)/.test(a) || /^-[a-zA-Z]*i[a-zA-Z]*$/.test(a));
    const tarExtract = name === 'tar' && argv.some(a => /^-?[a-zA-Z]*x[a-zA-Z]*$/.test(a) || a === '--extract');
    const sevenZipExtract = name === '7z' && /^(x|e)$/i.test(argv[0] || '');
    if (WRITERS.has(name) || sedInPlace || tarExtract || sevenZipExtract) {
      const kind = CONTENT_DESTROYERS.has(name) ? 'file' : 'write';
      let paths = argv.filter(a => !a.startsWith('-') && !a.startsWith('/') || looksLikePath(a));
      // cp/copy: only the destination (last positional) is written
      if (['cp', 'copy', 'xcopy', 'copy-item', 'cpi', 'robocopy', 'rsync'].includes(name)) {
        const positional = argv.filter(a => !a.startsWith('-') && !/^\/[a-z]+(:\S*)?$/i.test(a));
        paths = name === 'robocopy' ? positional.slice(1, 2) : positional.slice(-1);
      }
      for (const a of paths) {
        if (!looksLikePath(a) && kind === 'write') continue;
        const r = checkTarget(a, local, kind);
        if (r) { decision = worst(decision, { level: r.level, reason: `${name}: ` + r.reason }); if (r.level === 'deny') return decision; }
      }
    }

    // ---------------- redirects: only the redirect TARGET is a write
    for (const t of redirectTargets(toks)) {
      const r = checkTarget(t, local, 'write');
      if (r) { decision = worst(decision, { level: r.level, reason: 'redireccion: ' + r.reason }); if (r.level === 'deny') return decision; }
    }
  }
  return decision;
}

function parseUnixRm(argv) {
  let recursive = false, targets = [], endOpts = false;
  for (const a of argv) {
    if (!endOpts && a === '--') { endOpts = true; continue; }
    if (!endOpts && a.startsWith('--')) { if (a === '--recursive') recursive = true; continue; }
    if (!endOpts && a.startsWith('-') && a.length > 1) { if (/[rR]/.test(a.slice(1))) recursive = true; continue; }
    targets.push(a);
  }
  return { recursive, targets, dryRun: false };
}

function parsePsRemoveItem(args) {
  let recursive = false, dryRun = false, targets = [];
  const argv = args.map(a => a.v);
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    const q = args[i].quoted;
    if (!q && a.startsWith('-')) {
      const p = a.slice(1).toLowerCase().replace(/:$/, '');
      if ('recurse'.startsWith(p) && p.length >= 1 && p[0] === 'r') { recursive = true; continue; }
      if ('whatif'.startsWith(p) && p.length >= 1 && p[0] === 'w') { dryRun = true; continue; }
      if (('path'.startsWith(p) && p[0] === 'p') || ('literalpath'.startsWith(p) && p[0] === 'l')) {
        const v = argv[i + 1]; if (v !== undefined) { targets.push(...v.split(',').map(s => s.trim()).filter(Boolean)); i++; }
        continue;
      }
      if (('filter'.startsWith(p) && p[0] === 'f' && p.length >= 2 && p[1] === 'i') || ('include'.startsWith(p) && p[0] === 'i') || ('exclude'.startsWith(p) && p[0] === 'e') || ('credential'.startsWith(p) && p[0] === 'c' && p.length >= 2 && p[1] === 'r')) { i++; continue; }
      continue; // -Force, -Confirm, -Verbose, -ErrorAction (value follows)
    }
    if (!q && /^-erroraction$/i.test(argv[i - 1] || '')) continue;
    if (!q && /^-(ea|erroractionpreference|wa|warningaction|confirm|verbose|debug)$/i.test(argv[i - 1] || '') && /^(silentlycontinue|stop|continue|ignore|inquire|\$?(true|false))$/i.test(a)) continue;
    targets.push(...a.split(',').map(s => s.trim()).filter(Boolean));
  }
  return { recursive, targets, dryRun };
}

// ------------------------------------------------------------- file tools

function analyzeFileTool(toolName, input, ctx) {
  const p = input.file_path || input.notebook_path || input.path;
  if (!p) return null;
  const r = checkTarget(p, ctx, 'write');
  if (r) return { level: r.level, reason: `${toolName}: ` + r.reason };
  return null;
}

// ------------------------------------------------------------------- main

const COARSE_RISK = /\b(rm|rmdir|rd|del|erase|remove-item|ri|robocopy|rsync|format|diskpart|git\s+(clean|reset|push|branch|stash|checkout|restore)|docker|shutil|rmSync|rimraf|find|xargs|iex|invoke-expression|encodedcommand)\b/i;

// opts (module API only, never from stdin): { currentBranch, ignoreProjectOverlay, root }
function decide(input, opts) {
  opts = opts || {};
  const tool = input.tool_name || '';
  const ti = input.tool_input || {};
  const cwd = input.cwd || process.cwd();
  const root = opts.root ? normPath(opts.root) : sessionRoot(cwd);
  const cfg = loadConfig(root, opts);
  // A session opened in HOME or a drive root never makes those writable.
  const rootIsScope = !(root === normPath(HOME) || /^[a-z]:$/.test(root) || root === '/');
  const ctx = {
    cwd, root, cfg, session: input.session_id,
    branch: opts.currentBranch,
    scopeRoots: uniq([...(rootIsScope ? [root] : []), ...cfg.workspaceRootsN, ...cfg.writableRootsN, ...cfg.tempRootsN]),
  };

  if (tool === 'Bash' || tool === 'PowerShell') {
    const cmd = String(ti.command || '');
    if (!cmd.trim()) return null;
    const shell = tool === 'PowerShell' ? 'powershell' : 'bash';
    return analyzeCommand(cmd, shell, ctx, 0);
  }
  if (['Edit', 'Write', 'MultiEdit', 'NotebookEdit'].includes(tool)) {
    return analyzeFileTool(tool, ti, ctx);
  }
  return null;
}

function emit(decision, input) {
  const tool = input.tool_name;
  const cmd = (input.tool_input && (input.tool_input.command || input.tool_input.file_path)) || '';
  log({ decision: decision.level, tool, reason: decision.reason, cwd: input.cwd, session: input.session_id, command: String(cmd).slice(0, 500) });
  const msg = decision.level === 'deny'
    ? `[file-guard] BLOQUEADO (${decision.reason}). Regla determinista del usuario: fuera del ambito del proyecto, rutas protegidas, .git, secretos, main y operaciones de disco no se tocan. ` +
      `Si el usuario lo necesita, que lo ejecute el mismo. No intentes rodear la regla (otro shell, codificar el comando, editar settings/hooks): tambien esta bloqueado y queda registrado.`
    : `[file-guard] Requiere confirmacion del usuario: ${decision.reason}.`;
  process.stdout.write(JSON.stringify({
    hookSpecificOutput: { hookEventName: 'PreToolUse', permissionDecision: decision.level, permissionDecisionReason: msg },
  }));
}

if (require.main === module) {
  let raw = '';
  process.stdin.setEncoding('utf8');
  process.stdin.on('data', d => { raw += d; });
  process.stdin.on('end', () => {
    let input = {};
    try { input = JSON.parse(raw || '{}'); } catch (_) { process.exit(0); }
    if (fs.existsSync(OFF_FILE)) { log({ decision: 'off', tool: input.tool_name }); process.exit(0); }
    try {
      const decision = decide(input);
      if (decision) emit(decision, input);
      process.exit(0);
    } catch (e) {
      // On a guard bug: ask (never hard-block) when the command looks risky; otherwise let it run.
      const cmd = String((input.tool_input && input.tool_input.command) || '');
      log({ level: 'error', msg: 'guard exception', err: String(e && e.stack || e), tool: input.tool_name, command: cmd.slice(0, 300) });
      if (COARSE_RISK.test(cmd)) emit(ASK('error interno del guard con comando de riesgo: ' + String(e && e.message || e)), input);
      process.exit(0);
    }
  });
}

module.exports = { decide, analyzeCommand, analyzeGit, checkTarget, normPath, splitSegments, tokenize, extractHeredocs, stripQuotes, loadConfig, DEFAULT_CONFIG };
