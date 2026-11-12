# Validation 01 · Runs list, download and Re-run API

Feature: `analysis-runs` · Epic: `04-runs-segment` · Ticket: `01-runs-list-and-detail-api`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
# HFS standalone: the exact `docker run` of services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and `runs.workerLastTickAt`.

## Preconditions

- Docker Desktop with Linux containers; ports 5486, 5171, 5162 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/tests-pending-at-discharge`.
- Create RUN_OK: `curl -s -X POST $H -H "Idempotency-Key: v401" -d '{}' $A/runs`, poll `GET $H $A/runs/<id>` until `ok` (up to 3 minutes). Then create RUN_FAIL: the same with key `v402` and body `{"blocks":[{"id":"tests-pending-at-discharge-b2","code":"select collected_ts from v_pending_at_discharge"}]}`, poll until `failed`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $H "$A/runs"` | 200; `items[0].id` is RUN_FAIL and `items[1].id` is RUN_OK; `counts` is `{"all":2,"failed":1,"previews":0}`; `schedule.weekday` 1, `schedule.time` `06:00`, `schedule.timeZone` `America/Chicago`, `schedule.nextFireAt` an instant in the future |
| 2 | `curl -s $H "$A/runs?filter=failed"` | One item, RUN_FAIL, with a non-empty `reason` |
| 3 | `curl -s $H "$A/runs?filter=previews"` | `items` empty |
| 4 | `curl -s -D - $H -o out.csv "$A/runs/RUN_OK/outputs/pending/csv"` | Status 200; `Content-Type` starts `text/csv`; `Content-Disposition` contains `tests-pending-at-discharge_RUN_OK_pending.csv`; the first line of `out.csv` is `encounter_id,discharge_ts,service_line,order_id,test_code,test_name,ordered_ts,resulted_ts,hours_to_result`; the number of lines minus one equals `totalRows` of that output in `GET $A/runs/RUN_OK` |
| 5 | `curl -s $H "$A/runs/RUN_OK/outputs/summary/csv"` | First line `name,value,unit` |
| 6 | `curl -s -o /dev/null -w "%{http_code}" $H "$A/runs/RUN_OK/outputs/nope/csv"` | `404` |
| 7 | `curl -s -X PUT $H -d '{"periodStart":"2026-08-01","periodEnd":"2026-09-30","serviceLine":"all"}' $A/parameters` | 200 |
| 8 | `curl -s -X POST $H -H "Idempotency-Key: v403" "$A/runs/RUN_OK/re-run"` | 202; `parameters.periodStart` `2026-07-01`; `reRunOf` equals RUN_OK; `trigger` `person`; `blocks` has 9 entries. Note the id as RUN_RE |
| 9 | Poll `GET $H $A/runs/RUN_RE` until finished (up to 3 minutes) | `ok` |
| 10 | `curl -s $H "$A/runs"` | `items[0].id` is RUN_RE; `counts.all` 3 |
| 11 | `curl -s $H http://localhost:5162/analyses/pending-by-weekday/runs` | `items` empty, `counts` all zero, `schedule` null |
| 12 | `curl -s http://localhost:5162/openapi/v1.json` | Contains `ListRuns`, `DownloadOutput`, `ReRun` |
| 13 | `pnpm --filter @titration/titration check` and `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
rm -f out.csv
```
