# Validation 04 · Read an analysis and create one

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Ticket: `04-analysis-read-and-create`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`. PowerShell: `$env:ConnectionStrings__titration = "Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration"` before the dev command.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"database":"available"`.

## Preconditions

- Docker Desktop running; ports 5484 and 5162 free.
- `B` stands for `http://localhost:5162`. `J` stands for `-H "Content-Type: application/json"`.
- `TPAD` stands for the `id` of `Tests Pending at Discharge`: take it from `curl -s "B/analyses?folder=<id of Pending at discharge from B/analyses/folders>"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s B/analyses/TPAD` | 200; `title` "Tests Pending at Discharge", `lifecycle` "published", `version` "v1.2.0", `run.version` "v1.2.0", `dataAsOf` "2026-10-06T04:12:00Z", `periodStart` "2026-07-01", `periodEnd` "2026-09-30", `serviceLine` "all", `views` with 7 entries, `blocks` with 9 entries whose `position` run 1 to 9 |
| 2 | In the same body, block 1 | `type` "commentary", `language` "markdown", `inDocument` true, `clinicalDraft.state` "needs-review", `clinicalDraft.acceptedBy` "Maya Okafor", `clinicalDraft.sourceDocument` "Discharge checklist policy.pdf", `outputs` empty, `code` non-empty |
| 3 | Block 2 | `type` "query", `language` "sql", `inDocument` false, `summary` "3,917 rows · 0.8 s", one output with `kind` "table", `table.rows` length 5, `table.totalRows` 3917, `table.columns` length 9, `source.version` "v1.2.0", `source.dataAsOf` "2026-10-06T04:12:00Z" |
| 4 | Block 6 | `type` "chart", one output with `kind` "chart" and `chart.series[0].data` (or the spec's point list) of length 13 |
| 5 | Block 8 and block 9 | Block 8 `type` "commentary", `outputs` empty, `code` non-empty and `summary` "4 recommendations"; block 9 `type` "measure" with one output `kind` "measures" and 4 entries |
| 6 | `curl -s -i B/analyses/nope` | 404 `"code":"analysis-not-found"` |
| 7 | `curl -s -i -X POST B/analyses/from-template J -H "Idempotency-Key: v-tpl-1" -d '{"template":"tpad","title":"Tests Pending at Discharge","periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"all"}'` | 201; `lifecycle` "draft", `folderId` "unsorted", `owner` "Maya Okafor", `version` null, `run` null, `views` 7 entries, `blocks` 8 entries; note `id` as N |
| 8 | In that body | Block 1 `type` "query", `title` "Pending tests in the period", `inDocument` false, `summary` null, `outputs` empty; blocks 2 to 8 `inDocument` true; block 5 `type` "chart"; block 7 `type` "commentary"; block 8 `type` "measure" |
| 9 | Repeat step 7 exactly | 200 with `id` N |
| 10 | `curl -s "B/analyses?folder=unsorted"` | 3 items, the first with `id` N |
| 11 | `curl -s -i -X POST B/analyses/from-template J -H "Idempotency-Key: v-tpl-2" -d '{"template":"ed-tat","title":"X","periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"all"}'` | 400 `validation-failed`, `message` "Template not available" |
| 12 | Same with `"title":""` and key `v-tpl-3`, template `tpad` | 400 `message` "Name is required" |
| 13 | Same with `periodEnd` "2026-06-30" and key `v-tpl-4` | 400 `message` "Period end is before its start" |
| 14 | Same with `serviceLine` "Dermatology" and key `v-tpl-5` | 400 `message` "Service line not available" |
| 15 | `curl -s -i -X POST B/analyses/from-data J -H "Idempotency-Key: v-data-1" -d '{"viewIds":["encounters"],"title":"Encounters this quarter","periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"Hospital Medicine"}'` | 201; `serviceLine` "Hospital Medicine", `views` 1 entry, `blocks` 1 entry with `title` "encounters as a table", `type` "query", `inDocument` false, `summary` "5 sample rows", one output `kind` "table" with 5 rows and `totalRows` 11482; `description` "Started from encounters" |
| 16 | `curl -s -i -X POST B/analyses/from-data J -H "Idempotency-Key: v-data-2" -d '{"viewIds":["encounters","lab_orders","lab_results"],"title":"Three views","periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"all"}'` | 201; block 1 `title` "encounters joined with 2 more"; its `code` contains `join` twice and `encounter_id` |
| 17 | Same with `"viewIds":[]` and key `v-data-3` | 400 `message` "Pick at least one view" |
| 18 | Same with `"viewIds":["nope"]` and key `v-data-4` | 404 `view-not-found` |
| 19 | `curl -s B/openapi/v1.json` | Contains `"operationId":"GetAnalysis"`, `"CreateAnalysisFromTemplate"`, `"CreateAnalysisFromData"` and schemas `Analysis`, `Block`, `Output`, `ClinicalDraft`, `Column` |
| 20 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
