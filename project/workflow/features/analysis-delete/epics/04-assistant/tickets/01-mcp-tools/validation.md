# Validation 01 · MCP tools to preview and delete an analysis

Feature: `analysis-delete` · Epic: `04-assistant` · Ticket: `01-mcp-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, mcp http://localhost:5360, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:3200/capabilities` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-delete` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `pnpm --filter @titration/mcp test 2>&1 \| grep -E 'Passed!\|Failed!' \| tail -5` | Only `Passed!` lines, no `Failed!` |
| 2 | Offline: `cd services/mcp && dotnet test Titration.Mcp.Tests --filter "DisplayName~delete_analysis\|FullyQualifiedName~DeleteAnalysis\|FullyQualifiedName~delete_analysis" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -3` | At least one `Passed!` line, no `Failed!`, no `No test matches` |
| 3 | `curl -s http://localhost:3200/capabilities \| python3 -c "import sys; t=sys.stdin.read(); print('titration_preview_delete_analysis' in t, 'titration_delete_analysis' in t)"` | `True True` |
| 4 | Offline: `grep -o 'titration_preview_delete_analysis\|titration_delete_analysis' services/mcp/README.md | sort -u | wc -l` | `2` or more |
| 5 | Offline: `pnpm --filter @titration/mcp check 2>&1 \| grep -ci ' error '` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
