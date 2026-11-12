# Validation 03 · Re-run and Download CSV

Feature: `analysis-runs` · Epic: `04-runs-segment` · Ticket: `03-re-run-and-download`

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

- Docker Desktop with Linux containers; ports 5486, 5171, 5162, 5184 free. Browser 1440 × 900 with downloads allowed to a known folder.
- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `A` means `http://localhost:5162/analyses/tests-pending-at-discharge`.
- Create an ok run: `curl -s -X POST $H -H "Idempotency-Key: v431" -d '{}' $A/runs`, poll until `ok`. Note its id as RUN_OK. Then `curl -s -X PUT $H -d '{"periodStart":"2026-08-01","periodEnd":"2026-09-30","serviceLine":"all"}' $A/parameters`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/tests-pending-at-discharge/runs/RUN_OK; with the `pending` output shown, click Download CSV | A file named `tests-pending-at-discharge_RUN_OK_pending.csv` is downloaded; its first line is `encounter_id,discharge_ts,service_line,order_id,test_code,test_name,ordered_ts,resulted_ts,hours_to_result`; it has more than 1,000 lines |
| 2 | Select the `summary` output; click Download CSV | A file `tests-pending-at-discharge_RUN_OK_summary.csv` whose first line is `name,value,unit` |
| 3 | Click Re-run | The URL changes to a new run id; the list shows the new run first with "running", the trigger is a person's name, the second line reads "Jul 1 – Sep 30 · All"; the Runs count in the views line reads Runs 2 |
| 4 | Without reloading, wait up to 3 minutes | The row turns to "ok"; the detail's facts list includes "Re-run of" followed by the original run's name |
| 5 | Click Re-run again on the original run, then within 3 seconds click Re-run on the new run | The second attempt shows "A run is already in progress" in the detail; the URL does not change on that second click |
| 6 | Wait until no run is running; `curl -s $H "$A/runs"` | `counts.all` is 3 or 4; every item has a `status` of `ok` |
| 7 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
