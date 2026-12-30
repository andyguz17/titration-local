# Validation 02 · The renderer container in the stack and in the deploy

Feature: `analysis-page-craft` · Epic: `02-server-page-check` · Ticket: `02-renderer-container`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:3600/health` prints `200`.

## Preconditions

- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-page-craft` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker ps --format '{{.Names}}' \| grep -c 'page-renderer'` | `1` or more |
| 2 | `curl -s http://localhost:3600/health` | The JSON names the page renderer and reports it reachable |
| 3 | `C=$(docker ps --format '{{.Names}}' \| grep page-renderer \| head -1); docker inspect -f '{{.HostConfig.Memory}} {{.HostConfig.NanoCpus}} {{.HostConfig.Init}}' $C` | Memory above 0, NanoCpus above 0, Init `true` |
| 4 | `docker exec $C sh -c 'timeout 5 node -e "fetch(\\"https://example.com\\").then(()=>console.log(\\"out\\")).catch(()=>console.log(\\"blocked\\"))"'` (same `$C`) | `blocked` |
| 5 | `docker inspect -f '{{range .Config.Env}}{{println .}}{{end}}' $C \| grep -ci 'key\|secret\|password\|token'` | `0` |
| 6 | Offline: `docker compose -f infra/compose/compose.yaml --profile assistant config >/dev/null && echo ok` | `ok` |
| 7 | Offline: `grep -c -i 'page-renderer' apphost/README.md infra/compose/README.md` | Each file 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
