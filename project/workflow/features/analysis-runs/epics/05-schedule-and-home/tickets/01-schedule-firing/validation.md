# Validation 01 · Schedule firing

Feature: `analysis-runs` · Epic: `05-schedule-and-home` · Ticket: `01-schedule-firing`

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
- `PSQL` means `docker exec titration-pg-validate psql -U postgres -d titration -c`; `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PSQL "update analysis_schedules set next_fire_at = now() where analysis_id='tests-pending-at-discharge'"`; wait 10 seconds; `PSQL "select trigger, status, scheduled_for is not null from analysis_runs where analysis_id='tests-pending-at-discharge' order by queued_at desc limit 1"` | `schedule`, `queued` or `running` or `ok`, `t` |
| 2 | `PSQL "select next_fire_at at time zone 'America/Chicago' from analysis_schedules where analysis_id='tests-pending-at-discharge'"` | A Monday at 06:00:00 later than now |
| 3 | Wait 20 seconds; `PSQL "select count(*) from analysis_runs where analysis_id='tests-pending-at-discharge' and trigger='schedule'"` | `1` |
| 4 | `PSQL "insert into analysis_schedules (organization_id, analysis_id, weekday, time, time_zone, next_fire_at) values ('northgate-health','pending-by-weekday',1,'06:00','America/Chicago',now())"`; wait 10 seconds; `PSQL "select count(*) from analysis_runs where analysis_id='pending-by-weekday'"` and `PSQL "select next_fire_at > now() from analysis_schedules where analysis_id='pending-by-weekday'"` | `0` and `t` |
| 5 | Poll `PSQL "select status from analysis_runs where analysis_id='tests-pending-at-discharge' and trigger='schedule'"` until `ok` (up to 3 minutes); then `curl -s -X POST $H -H "Idempotency-Key: v501" -d '{}' http://localhost:5162/analyses/tests-pending-at-discharge/runs`; immediately `PSQL "update analysis_schedules set next_fire_at = now() where analysis_id='tests-pending-at-discharge'"`; wait 10 seconds; `PSQL "select next_fire_at <= now() from analysis_schedules where analysis_id='tests-pending-at-discharge'"` | `t` (still due, not advanced while the manual run is active) |
| 6 | Poll `curl -s $H http://localhost:5162/analyses/tests-pending-at-discharge/runs` until no item is `queued` or `running` (up to 3 minutes); wait 10 seconds; `PSQL "select count(*) from analysis_runs where analysis_id='tests-pending-at-discharge' and trigger='schedule'"` and `PSQL "select next_fire_at > now() from analysis_schedules where analysis_id='tests-pending-at-discharge'"` | `2` and `t` |
| 7 | `curl -s $H http://localhost:5162/analyses/tests-pending-at-discharge/runs` | The newest item has `"trigger":"schedule"`; `schedule.nextFireAt` is in the future |
| 8 | Read the service console output | Lines for fired schedules carry the analysis id, the run id and `scheduledFor`; one skip line names `pending-by-weekday` with `not_published` |
| 9 | `pnpm --filter @titration/titration check` and `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
