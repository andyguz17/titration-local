---
name: aspire-windows-blocked
description: "Since 2026-10-28 `aspire run` cannot start on Andy's Windows box: the apphost's python-runtime steps are Linux-only (fcntl); stack validations need Linux"
metadata:
  node_type: memory
  type: project
  originSessionId: 746e0e4a-4206-4653-8ffe-5c5f3042a847
  modified: 2026-11-03T22:40:55.614Z
---

Found 2026-11-03 while executing assistant-reliability. `aspire run` (worktree or main) never gets titration, mcp, assistant or web up on this Windows box:

- `python-runtime-package` runs `python3 -I python_runtime_package.py`, which does `import fcntl` (POSIX only) and the setup step pulls `linux/amd64` images. Every run includes python-runtime since ADR 0022 amendment 2026-10-28; titration, mcp, assistant and web all WaitFor it. No Aspire CLI log exists between 2026-10-28 and 2026-11-03.
- On top of that, `python3` resolves to the Microsoft Store alias stub (`WindowsApps\python3.exe`); a shim exe copied from Python312 fixes that part only.
- The worktree apphost has its own user-secrets store (`apphost-<hash>`), so its generated `postgres-password` does not match the shared `titration-postgres-data` volume. Passing `--Parameters:postgres-password` from the store `apphost-4c58c0707419…` (lastCheck 2026-10-27) works (0 auth failures). Never print the value.
- WSL Ubuntu exists but has no dotnet, aspire, node or uv (python 3.10 only). Compose (infra/compose) builds from source but targets a Linux server and exposes no service ports.

**Why:** three stack restarts and an hour were lost before finding the fcntl line.

**How to apply:** treat validations that need `aspire run` as not runnable on this box; run offline validations only, say so plainly, and leave stack validations to /manual-validation on Linux or to Andy installing the toolchain in WSL. Offline vitest runs time out (5 s per test) when the stack builds in parallel: run them on a quiet machine with a 600 s tool timeout. dotnet test output is Spanish: assert on the exit code, never on "passed". Default vitest/dotnet reporters print no test names: grep a `vitest run --reporter=verbose <file>` instead. See [[worktree-assistant-key]], [[tests-deterministic-platform]].
