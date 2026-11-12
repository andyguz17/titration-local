# Validation 05 · The Assistant connects to the MCP per turn; Aspire wiring

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Ticket: `05-assistant-mcp-per-turn-and-apphost`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp ASSISTANT_MCP_PROBE_SECONDS=5 pnpm --filter @titration/assistant dev
```

Last three in the background. Ready when: `curl -s http://localhost:5162/health` answers 200; `curl -s http://localhost:5160/health` answers 200; `curl -s http://localhost:3010/health` answers 200 with `"mcp":"available"` and `"database":"available"`.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160 and 3010 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `C` means `{"page":{"path":"/","label":"Home","kind":"home"}}`.
- `F` is the name of the first folder in `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/folders`, and `K` the count of `curl -s -H "X-Organization-Id: northgate-health" "http://localhost:5162/analyses?folder=<its id>"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test` then `dotnet build apphost/apphost.cs` | All exit 0 |
| 2 | `curl -s http://localhost:3010/capabilities $H` | `tools` has entries with `"source":"mcp"` and `"exposure":"deferred"`, among them `titration_list_folders` and `hfs_run_sql` |
| 3 | `curl -s -N -X POST http://localhost:3010/conversations/val-mcp/turns $H -d '{"text":"How many analyses are in the folder '"$F"'? Use the tools and answer with the number.","context":'"$C"'}' \| tee /tmp/val-mcp.txt` | Ends with `event: done` and `"status":"answered"`; the file has `tool.started` with `"name":"search_tools"` and a later `tool.started` whose `name` is `titration_list_folders` or `titration_list_analyses` and whose `label` starts with `Titration:`; the answer contains the number `K` |
| 4 | Read the mcp terminal output since step 3 | Tool call lines with `organization` `northgate-health` and `user` `andy`; their `correlation` value appears in an `assistant.turn` line of the assistant terminal for `val-mcp` |
| 5 | `curl -s -N -X POST http://localhost:3010/conversations/val-mcp2/turns $H -d '{"text":"Read 3 sample rows of the first view of the analysis pending-by-weekday with the tools and tell me the column names.","context":'"$C"'}'` then `curl -s http://localhost:3010/conversations/val-mcp2 $H` | The turn has a step with `"name":"titration_get_view_sample_rows"` and a `line` starting with `Read 3 sample rows of`; the turn's `sources` contains `"dataMode":"de-identified"` |
| 6 | Stop the mcp server; wait 15 s; `curl -s http://localhost:3010/health` | `"mcp":"unavailable"` |
| 7 | `curl -s -N -X POST http://localhost:3010/conversations/val-mcp3/turns $H -d '{"text":"Search your tools for folders and tell me what you found.","context":'"$C"'}'` | Ends with `event: done` and `"status":"answered"`; a `tool.finished` for `search_tools` contains `No tool matches.` |
| 8 | `grep -n "Titration__BaseUrl\|ASSISTANT_MCP_URL" apphost/apphost.cs apphost/README.md` | Both names appear in both files |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev servers still running
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
