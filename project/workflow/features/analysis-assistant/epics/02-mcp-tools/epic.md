# Epic 02 · MCP tools

Feature: `analysis-assistant` · Status: see `state.json`

## Goal

`services/mcp` stops being a scaffold. It exposes real, typed tools over the HTTP API of Titration (library, blocks, parameters, runs, views, versions, publish, clinical draft) and over HFS (read only: run a SQL-on-FHIR query, list and read ViewDefinitions), in two groups named by service, with the identity headers forwarded exactly as they arrive and every call logged. The Assistant connects to the MCP once per turn with the turn's headers, finds the tools through `search_tools` and uses them: from Home it answers "how many analyses are in Discharge?" with real data and, after the person confirms, creates an analysis. A commentary block the Assistant adds is a clinical draft.

## Why this is one testable unit

The MCP is verifiable alone with the MCP Inspector or a `tools/list` request, and with Titration and HFS running every tool is verifiable by its effect on `GET /analyses/...`. The Assistant's use of it is visible in the stream (`tool.started` names) and in the database.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp pnpm --filter @titration/assistant dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`, `curl -s http://localhost:5160/health` answers 200, `curl -s http://localhost:3010/health` answers 200 with `"mcp":"available"` and `"database":"available"`.

`H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`. `T` means `http://localhost:5162/analyses`.

## Scenarios

### S1 · The MCP lists its tools by service

- Given: the MCP running
- When: `npx @modelcontextprotocol/inspector --cli http://localhost:5160/mcp --method tools/list`
- Then: the list has every `titration_` tool of tickets 02 and 03 and the three `hfs_` tools of ticket 04, no `ping`; read tools carry `readOnlyHint: true`, write tools `readOnlyHint: false`

### S2 · A read through the Assistant

- Given: a new conversation on Home
- When: the person sends "How many analyses are in the Discharge folder? Use the tools."
- Then: the stream has `tool.started` named `search_tools`, then `tool.started` named `titration_list_folders` or `titration_list_analyses`; the answer gives a count that matches `curl -s $H "$T?folder=<id of Discharge>"`; the answer ends with no sources line (no clinical data was read)

### S3 · A write through the Assistant, confirmed

- Given: a new conversation on Home (epic 03 landed)
- When: the person sends "Create an analysis named Weekly pending rate in Discharge from the TPAD template" and presses Accept on the plan
- Then: `tool.started` named `titration_create_analysis_from_template`; `GET $T?folder=<Discharge id>` lists "Weekly pending rate"; the Conversation shows the line "Created Weekly pending rate in Discharge" with an Open link

### S4 · HFS read only

- Given: the MCP running
- When: `tools/list`
- Then: the only `hfs_` tools are `hfs_run_sql`, `hfs_list_view_definitions`, `hfs_get_view_definition`; `tools/call hfs_run_sql` with `select count(*) as n from patient_demographics` and header `X-Organization-Id: northgate-health` answers rows with `n` greater than 0

### S5 · Headers forwarded, none invented

- Given: the MCP running
- When: `tools/call titration_list_folders` without `X-Organization-Id`
- Then: the tool fails with a message containing "X-Organization-Id"; the MCP log line has `organization` empty and no stack trace

### S6 · A commentary from the Assistant is a clinical draft

- Given: `pending-by-weekday` open in the Editor, the Conversation on it
- When: the person sends "Add a commentary block after block 1 that says the pending rate rose in September" and accepts the plan
- Then: the new block row shows "Clinical draft · needs review" in amber, the head says "1 clinical draft", the detail says "Drafted by the Assistant"; Home shows a "Needs review" row for it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-mcp-foundation` | M | none | Two tool groups, generated Titration client from OpenAPI, hand-written HFS client, header forwarding, logs, config, README |
| `02-titration-library-and-block-tools` | L | 01 | Folders, analyses, create from template and from data, move, parameters, add, delete, move block, in document |
| `03-titration-runs-views-and-versions-tools` | M | 01 | Run, run block, list and get runs, re-run, views, sample rows, profile, versions, restore, publish checks, publish, deprecate, request changes |
| `04-hfs-read-tools` | M | 01 | `hfs_run_sql`, `hfs_list_view_definitions`, `hfs_get_view_definition` |
| `05-assistant-mcp-per-turn-and-apphost` | M | epic 01 ticket 03, 02 | The Assistant connects per turn with the identity headers; MCP tools are deferred; labels; Aspire wiring |
| `06-clinical-draft-provenance` | M | 02 | Add block accepts a clinical draft provenance; the MCP sets it on commentary blocks |
