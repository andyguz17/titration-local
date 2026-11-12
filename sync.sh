#!/usr/bin/env bash
# Carries the local Titration working environment between machines.
#   ./sync.sh save      this machine -> this repo -> GitHub
#   ./sync.sh install   GitHub -> this repo -> this machine
#   ./sync.sh doctor    checks tools and secrets, changes nothing
# Linux / WSL only. Secrets never travel: see README.md.
# This repo is cloned at <titration>/.claude/titration-local (git-ignored by Titration).
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ORIGIN_HOME="/home/andres"                       # the paths stored in this repo are written for this home
TITRATION="$(cd "$HERE/../.." && pwd)"
SLUG="$(printf '%s' "$TITRATION" | sed 's/[^A-Za-z0-9]/-/g')"
MEMORY="$HOME/.claude/projects/$SLUG/memory"
STATE="$HOME/.local/state/titration-local"
MARK="$STATE/installed-commit"

WORKFLOW_EXCLUDES=(--exclude=secrets/ --exclude=locks/ --exclude=__pycache__/)
TOOLCHAIN_EXCLUDES=(--exclude=bin/)
HOOKS_EXCLUDES=(--exclude='*.log')

die() { echo "sync: $*" >&2; exit 1; }
say() { echo "sync: $*"; }

need_titration() {
  [ -e "$TITRATION/.git" ] && [ -f "$TITRATION/AGENTS.md" ] \
    || die "this repo must be cloned inside Titration, at <titration>/.claude/titration-local (found $TITRATION)."
}

remote_has_commits() { git -C "$HERE" ls-remote --heads origin 2>/dev/null | grep -q .; }
head_commit() { git -C "$HERE" rev-parse -q --verify HEAD 2>/dev/null || echo none; }

# Rewrites the home path inside text files, skipping the feature history (it is a record, not something that runs).
rewrite_home() { # <from> <to> <path>...
  local from="$1" to="$2"; shift 2
  [ "$from" = "$to" ] && return 0
  local p
  for p in "$@"; do
    [ -e "$p" ] || continue
    { grep -rIlF --exclude-dir=features --exclude-dir=.git -- "$from" "$p" 2>/dev/null || true; } \
      | while IFS= read -r f; do sed -i "s|$from|$to|g" "$f"; done
  done
}

scan_for_secrets() {
  local hits
  hits="$(grep -rIlE --exclude-dir=.git \
    'sk-ant-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY' \
    "$HERE" || true)"
  [ -z "$hits" ] || die "refusing to save, these files look like they hold a secret:
$hits"
}

cmd_save() {
  need_titration
  if remote_has_commits; then git -C "$HERE" pull --ff-only --quiet; fi
  local head; head="$(head_commit)"
  if [ "$head" != none ] && [ "$(cat "$MARK" 2>/dev/null || true)" != "$head" ]; then
    die "this machine has not installed the latest saved state ($head). Run ./sync.sh install first, then save."
  fi

  mkdir -p "$HERE/project" "$HERE/memory" "$HERE/home/hooks"
  rsync -a --delete "$TITRATION/.claude/agents/"    "$HERE/project/agents/"
  rsync -a --delete "$TITRATION/.claude/skills/"    "$HERE/project/skills/"
  rsync -a --delete "${WORKFLOW_EXCLUDES[@]}"  --delete-excluded "$TITRATION/.claude/workflow/"  "$HERE/project/workflow/"
  rsync -a --delete "${TOOLCHAIN_EXCLUDES[@]}" --delete-excluded "$TITRATION/.claude/toolchain/" "$HERE/project/toolchain/"
  rsync -a --delete "$MEMORY/" "$HERE/memory/"
  rsync -a --delete "${HOOKS_EXCLUDES[@]}" --delete-excluded "$HOME/.claude/hooks/" "$HERE/home/hooks/"
  cp "$HOME/.claude/settings.json" "$HERE/home/settings.json"

  rewrite_home "$HOME" "$ORIGIN_HOME" "$HERE/project" "$HERE/memory" "$HERE/home"
  scan_for_secrets

  git -C "$HERE" add -A
  if git -C "$HERE" diff --cached --quiet; then
    say "nothing new to save."
  else
    git -C "$HERE" commit --quiet -m "save from $(hostname) $(date +%Y-%m-%dT%H:%M)"
    git -C "$HERE" push --quiet -u origin HEAD
    say "saved and pushed $(git -C "$HERE" rev-parse --short HEAD)."
  fi
  mkdir -p "$STATE"; head_commit > "$MARK"
}

cmd_install() {
  need_titration
  if remote_has_commits; then git -C "$HERE" pull --ff-only --quiet; fi
  [ -d "$HERE/project/workflow" ] || die "this repo holds no saved state yet. Run ./sync.sh save on the machine that has it."

  local backup="$STATE/backup/$(date +%Y%m%d-%H%M%S)"
  mkdir -p "$STATE" "$MEMORY" "$HOME/.claude/hooks"
  # Whatever install replaces or removes on this machine is moved to the backup folder, never lost.
  rsync -a --delete --backup --backup-dir="$backup/agents"    "$HERE/project/agents/"    "$TITRATION/.claude/agents/"
  rsync -a --delete --backup --backup-dir="$backup/skills"    "$HERE/project/skills/"    "$TITRATION/.claude/skills/"
  rsync -a --delete --backup --backup-dir="$backup/workflow"  "${WORKFLOW_EXCLUDES[@]}"  "$HERE/project/workflow/"  "$TITRATION/.claude/workflow/"
  rsync -a --delete --backup --backup-dir="$backup/toolchain" "${TOOLCHAIN_EXCLUDES[@]}" "$HERE/project/toolchain/" "$TITRATION/.claude/toolchain/"
  rsync -a --delete --backup --backup-dir="$backup/memory"    "$HERE/memory/" "$MEMORY/"
  rsync -a --delete --backup --backup-dir="$backup/hooks"     "${HOOKS_EXCLUDES[@]}" "$HERE/home/hooks/" "$HOME/.claude/hooks/"
  if ! cmp -s "$HERE/home/settings.json" "$HOME/.claude/settings.json" 2>/dev/null; then
    mkdir -p "$backup"
    if [ -f "$HOME/.claude/settings.json" ]; then cp "$HOME/.claude/settings.json" "$backup/settings.json"; fi
    cp "$HERE/home/settings.json" "$HOME/.claude/settings.json"
  fi

  rewrite_home "$ORIGIN_HOME" "$HOME" \
    "$TITRATION/.claude/agents" "$TITRATION/.claude/skills" "$TITRATION/.claude/workflow" "$TITRATION/.claude/toolchain" \
    "$MEMORY" "$HOME/.claude/hooks" "$HOME/.claude/settings.json"

  mkdir -p "$TITRATION/.claude/workflow/locks" "$TITRATION/.claude/workflow/secrets" "$TITRATION/.claude/toolchain/bin"
  chmod 700 "$TITRATION/.claude/workflow/secrets"
  local py
  if command -v uv >/dev/null 2>&1 && py="$(uv python find 3.14 2>/dev/null)"; then
    ln -sfn "$py" "$TITRATION/.claude/toolchain/bin/python3"
  fi

  head_commit > "$MARK"
  if [ -d "$backup" ]; then say "replaced files were kept in $backup"; fi
  say "installed $(git -C "$HERE" rev-parse --short HEAD)."
  cmd_doctor || true
}

cmd_doctor() {
  local bad=0 out
  check() { # <label> <command...>
    local label="$1"; shift
    if out="$("$@" 2>&1)"; then printf '  ok       %-14s %s\n' "$label" "$(printf '%s' "$out" | head -1)"
    else printf '  MISSING  %-14s\n' "$label"; bad=1; fi
  }
  set +u
  if [ -s "$HOME/.nvm/nvm.sh" ]; then . "$HOME/.nvm/nvm.sh" >/dev/null 2>&1; nvm use 26 >/dev/null 2>&1 || true; fi
  set -u
  export PATH="$HOME/.dotnet:$HOME/.dotnet/tools:$PATH"
  echo "Tools:"
  check "node (26)"   node --version
  check pnpm          pnpm --version
  check "dotnet (10)" dotnet --version
  check aspire        aspire --version
  check uv            uv --version
  check "python 3.14" uv python find 3.14
  check docker        docker info --format '{{.ServerVersion}}'
  check gh            gh auth status
  check claude        claude --version
  echo "Local state:"
  if [ -s "$TITRATION/.claude/workflow/secrets/secrets.json" ]; then echo "  ok       secrets.json"
  else echo "  MISSING  secrets.json  (see README.md, Secrets)"; bad=1; fi
  if [ -f "$MEMORY/MEMORY.md" ]; then echo "  ok       memory ($MEMORY)"; else echo "  MISSING  memory"; bad=1; fi
  if [ "$(cat "$MARK" 2>/dev/null || true)" = "$(head_commit)" ]; then echo "  ok       in step with the saved state"
  else echo "  note     this machine has not installed the latest saved state"; fi
  return $bad
}

case "${1:-}" in
  save)    cmd_save ;;
  install) cmd_install ;;
  doctor)  cmd_doctor ;;
  *) echo "usage: ./sync.sh save | install | doctor" >&2; exit 2 ;;
esac
