# Validation 03 · Block authoring skills and the block-author agent

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Ticket: `03-block-authoring-skills-and-agent`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp pnpm --filter @titration/assistant dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`; `curl -s http://localhost:5160/health` answers 200; `curl -s http://localhost:3010/health` answers 200 with `"mcp":"available"`; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`.
- Requests are typed in one Conversation of the dock opened with `Ask` on http://localhost:5184/analyses/pending-by-weekday/editor, then Enter; when a box with `Reject` and `Accept` appears, click `Accept`; wait until `Send` is back (up to 180 s).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test` | Both exit 0 |
| 2 | `curl -s http://localhost:3010/capabilities $H` | `agents` has `block-author` with `"model":"claude-sonnet-5-5"` and fixed tools exactly `read_analysis`, `titration_list_views`, `titration_get_view_sample_rows`, `titration_get_view_profile`, `hfs_list_view_definitions`, `hfs_get_view_definition`, `hfs_run_sql`; `skills` has `analysis-sql`, `analysis-compute`, `analysis-chart`, `analysis-commentary` |
| 3 | Request: `Add a SQL block after block 1 that counts rows per weekday.`; Accept; take snapshots every 3 s until done | At some point a working line starting with `Working: Block author`; at the end a new row at position 2 with `Unsaved changes`; lines `Added block 2 · ` and `Wrote block 2 · unsaved` |
| 4 | `curl -s http://localhost:3010/conversations $H`; newest id `X`; `curl -s http://localhost:3010/conversations/$X $H` | The last turn's steps, in order, include `confirm_plan`, `titration_add_block`, `delegate_block-author`, `set_block_code`; at least one step has `"agent":"block-author"` and `"name":"hfs_run_sql"` |
| 5 | Request: `Run block 2 and tell me what it shows.`; Accept if asked | Block 2 shows rows; a line `Ran block 2 · ok`; the answer ends with a sources line |
| 6 | Request: `Change block 1 so it groups by week.`; Accept | Block 1 shows `Unsaved changes`; the Editor list has the same number of rows as after step 3; `GET /conversations/$X` last turn has no `titration_add_block` step |
| 7 | Request: `Add a chart block after block 2 that charts block 2, and run it.`; Accept | A new row of type chart shows a chart (no red error state); a line `Ran block 3 · ok` |
| 8 | Request: `Write a one-paragraph conclusion as a commentary block at the end.`; Accept; take a snapshot | A new commentary row appears at the end (its row shows one status, `Unsaved changes` when there are any) and its detail reads `Clinical draft · needs review` and `Drafted by the Assistant`; the answer mentions review or a reviewer |
| 9 | Read the assistant terminal output since step 3 | The first `assistant.model` line of each turn with `agent` `assistant` carries only the fixed tools (local plus the client tools the page declares, 14 on the Editor); later lines of the turn add only what `search_tools` found and stay well below fixed plus the whole MCP catalog (14 + 31); lines with `agent` `block-author` carry its fixed MCP tools plus the client tools (observed 15) and never the whole catalog |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the four dev servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
