---
name: orphan-server-cleanup
description: "How to find and bring down orphan servers on the WSL box without touching another live session's stack (2026-11-06)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7ad54f54-5618-4e20-b503-0372de8145e4
  modified: 2026-11-06T15:19:08.240Z
---

Andy asked "bajá todos los servidores huérfanos que no correspondan a otra sesión" (2026-11-06) after two red gates by load. Orphan = a process whose parent is a WSL `Relay(...)`/`/init` (its session died) or a Docker container with neither a compose project nor the Aspire label `com.microsoft.developer.usvc-dev.creatorProcessId`. Found that day: 28 MSBuild `/nodemode:1 /nodeReuse:true` workers up to 2 days old, one `dotnet run --project /tmp/pf-model-*` left by a cancelled gate, 88 Postgres test containers (`ss-ingest-*`, `il-ingest-*`, `titration-runs-test-*`, `ingest-custody-test-*`, `pf-*`, `profile-journal-*`, ...) with no test host alive. Kept: every `aspire run` whose parent is a live `claude`, its dcp/dotnet/vite/nest children and MSBuild nodes, the Aspire containers of that dcp pid, the `python-runtime` compose project, and every Playwright MCP whose parent `claude` is alive (ListAgents shows the sessions).

**Why:** cancelled gates (vstest, Docker fixtures) leave containers and build nodes behind; three sessions on 6 cores pushed load to 200-300 and made every gate red for timing only.

**How to apply:** before a gate or a stack, inventory with `pgrep -x aspire` + `/proc/<pid>/cwd`, `ps` for MSBuild/`dotnet run /tmp`, `docker ps` with the two labels; kill only Relay-parented dotnet processes (SIGTERM is enough), `docker rm -f` only unlabeled test containers; ask or message the peer session (SendMessage) before touching anything with a live owner. Scripts: `kill_orphans.py` pattern (walk /proc, parent comm startswith Relay). Related: [[parallel-stacks-temp-ports]], [[wsl-stack-clean-reset]], [[local-delivery-workflow]].
