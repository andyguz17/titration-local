# Validation 07 · Views catalog

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Ticket: `07-views-catalog`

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

- Docker Desktop running; ports 5484 and 5162 free. `B` = `http://localhost:5162`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s B/analyses/views` | 200; 7 items whose `name` in order are encounters, lab_orders, lab_reports, lab_results, providers, test_catalog, v_pending_at_discharge |
| 2 | In that body, the item `v_pending_at_discharge` | `rowCount` 3917, `dataAsOf` "2026-10-06T04:12:00Z", `builtFrom` non-empty, `columns` with 9 entries, the first `name` "encounter_id" with a non-empty `meaning`, the last "hours_to_result" with `type` "number" |
| 3 | The item `providers` | `rowCount` 612 |
| 4 | `curl -s B/analyses/views/v_pending_at_discharge/sample` | 200; `columns` 9 entries; `rows` 5 entries, each an array of 9 values; `totalRows` 3917 |
| 5 | In those rows, the `hours_to_result` values | Numbers or null; at least one null is acceptable |
| 6 | `curl -s -i B/analyses/views/nope/sample` | 404 `"code":"view-not-found"` |
| 7 | `curl -s B/openapi/v1.json` | Contains `"operationId":"ListViews"`, `"GetViewSampleRows"` and schema `View` |
| 8 | `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
