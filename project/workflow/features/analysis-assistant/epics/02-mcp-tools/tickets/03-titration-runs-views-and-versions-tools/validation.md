# Validation 03 · Titration runs, views and versions tools

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Ticket: `03-titration-runs-views-and-versions-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5172 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
```

Last two in the background. Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`; `curl -s http://localhost:5160/health` answers 200.

## Preconditions

- Ports 5487, 5172, 5162 and 5160 free.
- `I` means `npx -y @modelcontextprotocol/inspector --cli http://localhost:5160/mcp --transport http --header "X-Organization-Id: northgate-health"`.
- `H` means `-H "X-Organization-Id: northgate-health"`; `T` means `http://localhost:5162/analyses`; `A` means `$T/pending-by-weekday`.
- `N` is the id of an analysis created with `$I --method tools/call --tool-name titration_create_analysis_from_template --tool-arg name="Validation three" --tool-arg folderId=<first folder id>` (plus any required argument the schema lists).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/mcp check` then `pnpm --filter @titration/mcp test` | Both exit 0 |
| 2 | `$I --method tools/list` | Contains the sixteen tools `titration_run_analysis`, `titration_run_block`, `titration_list_runs`, `titration_get_run`, `titration_re_run`, `titration_list_views`, `titration_get_view_sample_rows`, `titration_get_view_profile`, `titration_save_version`, `titration_list_versions`, `titration_get_version`, `titration_restore_version`, `titration_get_publish_checks`, `titration_publish_version`, `titration_deprecate_analysis`, `titration_request_clinical_draft_changes` |
| 3 | `$I --method tools/call --tool-name titration_run_block --tool-arg analysisId=pending-by-weekday --tool-arg blockId=pending-by-weekday-b1` | `line` starts with `Started a run of block`; note `data.runId` as `R` |
| 4 | Every 5 s, up to 60 s: `$I --method tools/call --tool-name titration_get_run --tool-arg analysisId=pending-by-weekday --tool-arg runId=$R` | Finally `data.status` is the finished status, the output has rows, and `sources.run` equals `R` with `sources.data` `de-identified` |
| 5 | `$I --method tools/call --tool-name titration_list_views --tool-arg analysisId=pending-by-weekday` | `data.views` non-empty; note the first `name` as `V` |
| 6 | `$I --method tools/call --tool-name titration_get_view_sample_rows --tool-arg analysisId=pending-by-weekday --tool-arg viewName=$V` | `data.rows` has 3 entries; `sources.data` is `de-identified` |
| 7 | `$I --method tools/call --tool-name titration_get_view_profile --tool-arg analysisId=pending-by-weekday --tool-arg viewName=$V` | `line` `Read the profile of <V>` |
| 8 | `$I --method tools/call --tool-name titration_save_version --tool-arg analysisId=$N --tool-arg message="From the MCP"` then `curl -s $H $T/$N/versions` | `line` `Saved version 0.1 · From the MCP`; the versions list has `"latest":"0.1"` |
| 9 | First `curl -s $H $T/$N` and, for every block whose `type` is `chart`, `$I --method tools/call --tool-name titration_delete_block --tool-arg analysisId=$N --tool-arg blockId=<its id>` (the template chart does not run on the sample data), then `$I --method tools/call --tool-name titration_save_version --tool-arg analysisId=$N --tool-arg message="Without chart"` (the publish checks read the saved version); then `$I --method tools/call --tool-name titration_run_analysis --tool-arg analysisId=$N` (note `data.runId` as `R2`), then every 5 s up to 120 s `$I --method tools/call --tool-name titration_get_run --tool-arg analysisId=$N --tool-arg runId=$R2` until `data.status` is a finished status, then `$I --method tools/call --tool-name titration_get_publish_checks --tool-arg analysisId=$N` | The run finishes (if it ends failed, report the failure sentence and stop here); `line` matches `N of M checks pass` with every check passing |
| 10 | `$I --method tools/call --tool-name titration_publish_version --tool-arg analysisId=$N --tool-arg message="Go"` then `curl -s $H $T/$N` | `line` `Published 1.0`; the analysis status is the published one |
| 11 | `$I --method tools/call --tool-name titration_restore_version --tool-arg analysisId=$N --tool-arg number=0.1` then `curl -s $H $T/$N/versions` | `line` starts with `Restored version 0.1 as `; the list has one more version than before |
| 12 | `$I --method tools/call --tool-name titration_deprecate_analysis --tool-arg analysisId=$N` then `$I --method tools/call --tool-name titration_run_analysis --tool-arg analysisId=$N` | First: `line` `Deprecated Validation three`; second: an error result with a sentence and no stack lines |
| 13 | Read the mcp terminal output since step 3 | One line per call with `tool`, `organization`, `durationMs`, `ok`; no line contains a row value from step 4 or 6 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both dev servers
docker rm -f titration-pg-validate titration-hfs-validate
```
