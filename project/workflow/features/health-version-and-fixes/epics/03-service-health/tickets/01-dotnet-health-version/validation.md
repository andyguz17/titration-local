# Validation 01 · Version and uptime in the .NET services' `/health`

Feature: `health-version-and-fixes` · Epic: `03-service-health` · Ticket: `01-dotnet-health-version`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, ingest http://localhost:5263, mcp http://localhost:5260, assistant http://localhost:3100.
```

Ready when: `curl -s http://localhost:5262/health` answers 200.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/health-version-and-fixes`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:5262/health \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['service'], d['version'], type(d['uptime_seconds']).__name__, d['started_at'][-1], d['timestamp'][-1], 'runs' in d)"` | `titration dev float Z Z True` (`int` instead of `float` also passes) |
| 2 | `curl -s http://localhost:5263/health \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['service'], d['version'], 'uptime_seconds' in d, 'started_at' in d, 'timestamp' in d)"` | `ingest dev True True True` |
| 3 | `curl -s http://localhost:5260/health \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['service'], d['version'], 'uptime_seconds' in d, 'started_at' in d, 'timestamp' in d)"` | `titration-mcp dev True True True` |
| 4 | `A=$(curl -s http://localhost:5262/health \| python3 -c "import json,sys; print(json.load(sys.stdin)['uptime_seconds'])"); sleep 5; B=$(curl -s http://localhost:5262/health \| python3 -c "import json,sys; print(json.load(sys.stdin)['uptime_seconds'])"); python3 -c "print(4 <= $B - $A <= 30)"` | `True` |
| 5 | `grep -n 'ENV.*TITRATION_VERSION' services/titration/Dockerfile services/ingest/Dockerfile services/mcp/Dockerfile` | Three lines, one per file, each containing `TITRATION_VERSION=${VERSION}` |
| 6 | `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/titration test 2>&1 \| grep -E 'Passed!|Failed!|^ *Failed [A-Za-z]' \| tail -30` | Only `Passed!` lines, no `Failed!` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
