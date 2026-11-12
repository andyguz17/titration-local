# Validation 02 · Titration library and block tools

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Ticket: `02-titration-library-and-block-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
```

Last two in the background. Ready when: `curl -s http://localhost:5162/health` answers 200; `curl -s http://localhost:5160/health` answers 200.

## Preconditions

- Ports 5487, 5172, 5162 and 5160 free.
- `I` means `npx -y @modelcontextprotocol/inspector --cli http://localhost:5160/mcp --transport http --header "X-Organization-Id: northgate-health"`.
- `H` means `-H "X-Organization-Id: northgate-health"`; `T` means `http://localhost:5162/analyses`.
- `F` is the `id` of the first folder in `curl -s $H $T/folders`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/mcp check` then `pnpm --filter @titration/mcp test --logger "console;verbosity=normal"` | Both exit 0; passing tests named after each of the twelve tools |
| 2 | `$I --method tools/list` | Contains `titration_list_folders`, `titration_create_folder`, `titration_list_analyses`, `titration_get_analysis`, `titration_create_analysis_from_template`, `titration_create_analysis_from_data`, `titration_move_analysis`, `titration_set_parameters`, `titration_add_block`, `titration_delete_block`, `titration_move_block`, `titration_set_block_in_document`; the first and third and fourth have `"readOnlyHint":true`, the others `false` |
| 3 | `$I --method tools/call --tool-name titration_create_analysis_from_template --tool-arg name="Validation two" --tool-arg folderId=$F` (plus any other required argument the tool's input schema from step 2 lists, with a sensible value) | JSON with `line` `Created Validation two in <folder name>` and `link.path` `/analyses/<id>/editor`; note `<id>` as `N` |
| 4 | `curl -s $H "$T?folder=$F"` | Lists an analysis named `Validation two` |
| 5 | `$I --method tools/call --tool-name titration_add_block --tool-arg analysisId=$N --tool-arg type=query --tool-arg title="One" --tool-arg code="select 1 as n"` | `line` starts with `Added block ` and ends with `· One` |
| 6 | `curl -s $H $T/$N` | The last block has `"title":"One"` and `"code":"select 1 as n"`; note its id as `B` |
| 7 | `$I --method tools/call --tool-name titration_get_analysis --tool-arg analysisId=pending-by-weekday` | Every block in `data.blocks` has a `code` field and none has a `rows` array |
| 8 | `curl -s -X POST $H -H "Content-Type: application/json" -H "Idempotency-Key: v2-run-$B" -d "{}" $T/$N/blocks/$B/runs` (202, note `id` as `R`), then poll `curl -s $H $T/$N/runs/$R` every 2 s until its status is no longer running or queued (60 s max); then `$I --method tools/call --tool-name titration_get_analysis --tool-arg analysisId=$N --tool-arg includeResults=true` | Block `B` has a non-null `result` (a `rows` array, or a failure sentence if HFS rejected the query); the other blocks of `pending-by-weekday` in step 7 were unaffected |
| 9 | `$I --method tools/call --tool-name titration_move_block --tool-arg analysisId=$N --tool-arg blockId=$B --tool-arg direction=up` then `curl -s $H $T/$N` | The block `B` is no longer last |
| 10 | `$I --method tools/call --tool-name titration_set_block_in_document --tool-arg analysisId=$N --tool-arg blockId=$B --tool-arg inDocument=true` | `line` `Block <n> is now in the Document` |
| 11 | `$I --method tools/call --tool-name titration_delete_block --tool-arg analysisId=$N --tool-arg blockId=nope` | An error result whose text is a sentence (no `   at ` stack lines) |
| 12 | `$I --method tools/call --tool-name titration_delete_block --tool-arg analysisId=$N --tool-arg blockId=$B` then `curl -s $H $T/$N` | Block `B` is gone |
| 13 | Read the mcp terminal output since step 3 | One log line per call above with `tool`, `organization` `northgate-health`, `durationMs` and `ok`; no line contains `select 1 as n` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both dev servers
docker rm -f titration-pg-validate titration-hfs-validate
```
