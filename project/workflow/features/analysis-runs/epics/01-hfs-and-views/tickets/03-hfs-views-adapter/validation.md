# Validation 03 · The HFS views adapter

Feature: `analysis-runs` · Epic: `01-hfs-and-views` · Ticket: `03-hfs-views-adapter`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
# HFS standalone: the exact `docker run` of services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and a `database` field that is not `unavailable`.

## Preconditions

- Docker Desktop is running; ports 5486, 5171, 5162 free.
- Every request below carries `-H "X-Organization-Id: northgate-health"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:5162/analyses/tests-pending-at-discharge/views` | 200; `items` has 7 entries; names are `v_pending_at_discharge`, `encounters`, `lab_orders`, `lab_results`, `lab_reports`, `test_catalog`, `providers` |
| 2 | In the same answer, the `v_pending_at_discharge` item | 9 columns in this order: `encounter_id`, `discharge_ts`, `service_line`, `order_id`, `test_code`, `test_name`, `ordered_ts`, `resulted_ts`, `hours_to_result`; the first column's `meaning` is `Pseudonymous encounter id`; `rowCount` between 2500 and 5000; `dataAsOf` is an ISO instant |
| 3 | `curl -s http://localhost:5162/analyses/tests-pending-at-discharge/views/v_pending_at_discharge/sample-rows` | 200; `rows` has exactly 3 entries; `columns` has 9 entries; every `encounter_id` value starts with `E-` (the ids the fhir-load CLI generates) |
| 4 | `curl -s -o /dev/null -w "%{http_code}" http://localhost:5162/analyses/tests-pending-at-discharge/views/nope/sample-rows` | `404` |
| 5 | `curl -s http://localhost:5162/analyses/tests-pending-at-discharge` | 200; the analysis lists the views it reads and includes `v_pending_at_discharge` |
| 6 | `docker exec titration-pg-validate psql -U postgres -d titration -c "\dt"` | No `analysis_views`, `analysis_view_columns` or `analysis_view_sample_rows`; `analysis_view_reads` is listed |
| 7 | `docker exec titration-pg-validate psql -U postgres -d titration -c "select view_name from analysis_view_reads where analysis_id='tests-pending-at-discharge' order by 1"` | Includes `v_pending_at_discharge` and `encounters` |
| 8 | `docker stop titration-hfs-validate`; within 60 seconds `curl -s -w "\n%{http_code}" http://localhost:5162/analyses/tests-pending-at-discharge/views` | Body has `"code":"hfs_unavailable"`; status `503`; the request returns in under 40 seconds |
| 9 | `docker start titration-hfs-validate`; wait until `curl -s http://localhost:5171/health` answers 200; repeat step 1 | 200 with 7 items |
| 10 | Read the service console output | Lines for HFS calls carry an Organization id, an operation name and a duration; no line contains `select` or a row value such as `E-2000` |
| 11 | `pnpm --filter @titration/titration check` and `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
