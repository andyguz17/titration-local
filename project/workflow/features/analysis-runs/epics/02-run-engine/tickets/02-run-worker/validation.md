# Validation 02 · The run worker

Feature: `analysis-runs` · Epic: `02-run-engine` · Ticket: `02-run-worker`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `runs.workerLastTickAt`.

## Preconditions

- Docker Desktop is running; ports 5486 and 5162 free. HFS is not needed (no HFS-backed block runs here).
- `PSQL` below means `docker exec titration-pg-validate psql -U postgres -d titration -c`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:5162/health` | 200; `runs.workerLastTickAt` is an instant within the last 5 seconds; `runs.oldestQueuedAgeSeconds` is null |
| 2 | `PSQL "insert into analysis_runs (organization_id, id, analysis_id, kind, status, trigger, triggered_by, queued_at, parameters) values ('northgate-health','run_val_01','weekend-discharges','analysis','queued','person','Validator',now(),'{\"periodStart\":\"2026-07-01\",\"periodEnd\":\"2026-09-30\",\"serviceLine\":\"all\"}'); insert into analysis_run_blocks (organization_id, run_id, block_id, position, title, type, code, status) values ('northgate-health','run_val_01','weekend-discharges-b1',1,'Intro','commentary','Weekend discharges','queued')"` | `INSERT 0 1` twice (if the seeded analysis `weekend-discharges` has no block `weekend-discharges-b1`, any block id string is accepted here because the run block carries its own code) |
| 3 | Wait 5 seconds; `PSQL "select status, claimed_by is not null as claimed, started_at is not null as started, finished_at is not null as finished, reason from analysis_runs where id='run_val_01'"` | `ok`, `t`, `t`, `t`, empty reason |
| 4 | `PSQL "select status from analysis_run_blocks where run_id='run_val_01'"` | `ok` |
| 5 | `PSQL "insert into analysis_runs (organization_id, id, analysis_id, kind, status, trigger, scheduled_for, queued_at, started_at, lease_until, claimed_by, parameters) values ('northgate-health','run_val_02','pending-by-weekday','analysis','running','schedule',now(),now(),now(),now() - interval '1 minute','ghost','{}'); insert into analysis_run_blocks (organization_id, run_id, block_id, position, title, type, code, status) values ('northgate-health','run_val_02','b1',1,'One','commentary','x','ok'),('northgate-health','run_val_02','b2',2,'Two','commentary','y','running'),('northgate-health','run_val_02','b3',3,'Three','commentary','z','queued')"` | Inserts succeed |
| 6 | Wait 5 seconds; `PSQL "select status, reason from analysis_runs where id='run_val_02'"` | `failed`, `Interrupted` |
| 7 | `PSQL "select position, status, reason from analysis_run_blocks where run_id='run_val_02' order by position"` | 1 `ok`; 2 `failed` `Interrupted`; 3 `not_run` with reason `Not run · stopped after block 2 failed` |
| 8 | Read the service console output | Lines with `run_val_01` carry an Organization id, the analysis id and a status; a sweep line names `run_val_02`; no line contains the text `Weekend discharges` (block code is never logged) |
| 9 | `pnpm --filter @titration/titration check` and `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
