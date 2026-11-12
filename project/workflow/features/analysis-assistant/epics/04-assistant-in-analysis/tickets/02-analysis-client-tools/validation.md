# Validation 02 · Analysis client tools

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Ticket: `02-analysis-client-tools`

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
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`; `curl -s http://localhost:3010/health` answers 200 with `"database":"available"`; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/pending-by-weekday`.
- Every browser request below is typed in the Conversation of the dock (Control+j, New conversation) on http://localhost:5184/analyses/pending-by-weekday/editor, then Enter, then wait until `Send` is back (up to 150 s). Requests name the tool so the model uses it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `read_analysis`, `set_block_code`, `run_block`, `save_version`, `read-only` and `unregisters` |
| 2 | Request: `Call read_analysis and tell me how many blocks there are and which segment I am on.`; take a snapshot | A line `Read Pending by Weekday · N blocks` with N equal to the rows in the Editor list; the answer says `editor` or `Editor` |
| 3 | Request: `Call set_block_code on block 1 with exactly this code: select 1 as n`; when the Plan box appears, click `Accept` (every change is confirmed first); take a snapshot | The row of block 1, the detail and the head show `Unsaved changes`; a line `Wrote block 1 · unsaved` |
| 4 | `curl -s $H $A` | Block 1's `code` is not `select 1 as n` (unchanged on the server) |
| 5 | Request: `Call run_block on block 1 and tell me the result.`; when the Plan box appears, click `Accept` (every change is confirmed first); take snapshots every 3 s until `Send` is back | Block 1 may show `Running` for an instant (a one-row query finishes faster than a snapshot, so missing it is not a failure); finally the block shows a result with one row and `n`; a line `Ran block 1 · ok`; the answer ends with a sources line |
| 6 | Request: `Call set_block_code on block 1 with exactly this code: select * from no_such_view, then call run_block on block 1.`; when the Plan box appears, click `Accept` (every change is confirmed first) | The row of block 1 is in the error state (red, with a reason); a line starting with `Ran block 1 · failed:` |
| 7 | Request: `Call set_block_code on block 1 with exactly this code: select 1 as n, then call save_version with the message From the Conversation.`; when the Plan box appears, click `Accept` (every change is confirmed first); take a snapshot | The head shows a version number and no `Unsaved changes`; a line `Saved version <number> · From the Conversation` |
| 8 | `curl -s $H $A/versions` | The latest version's message is `From the Conversation` |
| 9 | Navigate to http://localhost:5184/analyses/pending-by-weekday/data; in the same Conversation request: `Call select_block with position 2.`; read the URL; take a snapshot | The URL ends with `/editor`; block 2's row is selected; a line `Selected block 2` |
| 10 | Request: `Call open_segment with runs.`; read the URL | Ends with `/runs`; a line `Opened Pending by Weekday · Runs` |
| 11 | Request: `Call describe_page and tell me the segment it reports.` | The answer says runs; `curl -s http://localhost:3010/conversations/<newest> $H` shows a `describe_page` step with `"source":"client"` and `"outcome":"ok"` (tool results are never stored on steps) |
| 12 | Open http://localhost:5184/analyses/analysis-39ddc91100ba/editor (a deprecated analysis, "Validation three", left by the validation of 02-mcp-tools/03; if it is missing, publish and deprecate a fresh one through the MCP tools first); `Ask`; request: `Call set_block_code on block 1 with the code select 2 as n.`; if a Plan box appears, click `Accept` | A failed step line `This analysis is read-only`; no `Unsaved changes` in the head |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
