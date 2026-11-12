# Validation 02 · Home reads runs

Feature: `analysis-runs` · Epic: `05-schedule-and-home` · Ticket: `02-home-reads-runs`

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
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5486, 5171, 5162, 5184 free. Browser 1440 × 900.
- `PSQL` means `docker exec titration-pg-validate psql -U postgres -d titration -c`; `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $H http://localhost:5162/home/upcoming` | Items include "Tests Pending at Discharge" and "Pending Tests · Riverside" each with a text "never run"; no item mentions "Minimum Retest Interval" |
| 2 | `curl -s $H http://localhost:5162/home/attention` | No item with a title containing "run" and "failed" |
| 3 | `PSQL "update analysis_schedules set next_fire_at = now() where analysis_id='pending-tests-riverside'"`; poll `curl -s $H http://localhost:5162/analyses/pending-tests-riverside/runs` every 10 seconds until the newest item is `failed` (up to 3 minutes) | The newest run has `"trigger":"schedule"` and `"status":"failed"` |
| 4 | `curl -s $H http://localhost:5162/home/attention` | One item with title `Monday run of Pending Tests · Riverside failed`, a text containing `collected_ts` and `scheduled 06:30`, and an action labelled `Open run` whose target contains `/analyses/pending-tests-riverside/runs/run_` |
| 5 | `curl -s $H http://localhost:5162/home/upcoming` | The Riverside item reads "last run failed" |
| 6 | Open http://localhost:5184 | Needs you shows the "Run failed" row with the title of step 4 and an Open run button; Coming up shows Riverside at a Monday 06:30 with "last run failed" and Tests Pending at Discharge with "never run" |
| 7 | Click Open run | The Runs detail of that failed run opens (URL `/analyses/pending-tests-riverside/runs/run_…`) |
| 8 | `curl -s -X POST $H -H "Idempotency-Key: v502" -d '{"blocks":[{"id":"pending-tests-riverside-b1","code":"select * from v_pending_at_discharge limit 100"}]}' http://localhost:5162/analyses/pending-tests-riverside/runs`; poll its `GET` until `ok` (up to 3 minutes) | `ok` |
| 9 | `curl -s $H http://localhost:5162/home/attention` and `curl -s $H http://localhost:5162/home/upcoming` | No "run failed" item; the Riverside upcoming item reads "last run ok" |
| 10 | Reload http://localhost:5184 | Needs you has no Riverside row; Coming up reads "last run ok" for Riverside |
| 11 | `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
