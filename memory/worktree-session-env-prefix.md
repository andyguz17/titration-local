---
name: worktree-session-env-prefix
description: "Inside a worktree-isolated session (EnterWorktree) commands with `source`, `$PATH` or compound git are refused; validation files must carry a literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix (2026-11-04)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: df36f4b2-50c2-498c-86a3-ba1f5b69e447
  modified: 2026-11-04T01:53:00.616Z
---

Once a session has entered a worktree, the harness refuses any Bash command that runs `source …`, expands `$PATH` in an `env` prefix, or combines git with other commands, and the file-guard hook treats `<root>/.claude/` as outside the project (so `env.sh` there cannot be edited from the worktree). Subagents inherit the same limits, plus the launcher's Node 14 PATH.

**Why:** the first validator of plan-feedback 02/02 could not run a single command because validation.md said `source …/env.sh &&` (2026-11-04).
**How to apply:** write every shell command of a validation.md with the literal prefix `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs` (after `cd apphost &&` for aspire, never before a `cd`); edit the feature folder with a python heredoc, which the guard allows; split git commands one per call. See [[wsl-toolchain]].
