---
name: wsl-toolchain
description: "WSL toolchain for the Aspire stack set up 2026-11-04 (dotnet/aspire in ~/.dotnet, env.sh in .claude/toolchain) and what still needs Andy (GHCR login, Playwright MCP)"
metadata:
  node_type: memory
  type: project
  originSessionId: df36f4b2-50c2-498c-86a3-ba1f5b69e447
  modified: 2026-11-04T01:30:01.423Z
---

Since 2026-11-04 the WSL box has: Node 26.13 (nvm default 26), pnpm 12.14 global, .NET 10 SDK 10.0.403 + Aspire CLI 13.6.4 in `~/.dotnet` (user-level, no sudo), uv CPython 3.12.9, Chromium headless shell for Playwright in `~/.cache/ms-playwright` (headless launch verified 2026-11-04). `~/.local/bin/python3` is also uv's 3.12 (`uv python install 3.12 --preview --default`), so `python3` is 3.12 even without env.sh. `pnpm install --frozen-lockfile` done 2026-11-04 in the main checkout and in `.claude/worktrees/assistant-reliability`. `aspire certs trust` only partially succeeded (OpenSSL needs `SSL_CERT_DIR`).

Everything is wired through `/home/andres/Helios/titration/.claude/toolchain/env.sh` (git-ignored): `source` it in every shell that runs pnpm or `aspire run` (nvm 26, PATH for ~/.dotnet, python3 → 3.12 shim, SSL_CERT_DIR). The file-guard hook blocks writes outside the project (`~/.bashrc`, `~/.local/share/...`), so nothing persistent lives in the profile.

Andy did both on 2026-11-04: `docker login ghcr.io` (the four python-runtime release images are now local by digest, a cold `aspire run` pulls nothing) and `claude mcp add --scope user playwright` (`npx -y @playwright/mcp@latest`). The Playwright MCP connects only in a session launched from a shell whose `node` is 26: a session that inherited Node 14 shows CONNECTION_CLOSED, so open a new terminal before starting a session that needs the browser. Sessions titration-77 (/execute plan-feedback) and titration-17 (manual-validation assistant-reliability) shared the box on 2026-11-04: only one Aspire stack at a time, message before starting it.

Digest pitfall (2026-11-04): the images pulled by tag `v0.1.2` carry other digests than `apphost/python-runtime.release.json`; setup checks presence by the release digest, so pull each image as `ghcr.io/heliossoftware/python-runtime-<role>@sha256:<release digest>` (done for runtime, service, tools, registry). A Claude session only sees the Playwright MCP tools if it was launched after the registration from a Node 26 shell; `claude --resume` from such a shell reconnects it.

**Why:** the stack validations moved from Windows to WSL (see [[aspire-stack-linux-only]]) and the box had nothing installed.
**How to apply:** before any validator or `aspire run`, prefix the command with `source .../.claude/toolchain/env.sh &&`; check `docker images | grep python-runtime` and `claude mcp list` before promising a stack validation.

**pidfd pitfall (2026-11-04 evening):** main's `apphost/python_runtime_setup.py` since Alvaro's c254b89 (2026-11-03) calls `os.pidfd_open`, and uv's CPython 3.12.9 (both `~/.local/bin/python3` and the toolchain shim) reports `hasattr(os, "pidfd_open") == False` on this box, while `/usr/bin/python3` 3.10.12 reports True (kernel 6.18 is fine; the python-build-standalone build lacks the binding). So every worktree cut from main after that commit crashes in python-runtime-setup with AttributeError and titration never starts. My assistant-reliability stack ran the older script. Workarounds: point the apphost's python at `/usr/bin/python3` uncommitted, or fix the script to fall back when `pidfd_open` is missing (new branch from main). Andy decides which python the toolchain pins; titration-07 hit it first.
