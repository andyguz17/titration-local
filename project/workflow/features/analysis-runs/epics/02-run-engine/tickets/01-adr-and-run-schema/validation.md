# Validation 01 · ADR 0019 and the runs schema

Feature: `analysis-runs` · Epic: `02-run-engine` · Ticket: `01-adr-and-run-schema`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with a `database` field that is not `unavailable`.

## Preconditions

- Docker Desktop is running; ports 5486 and 5162 free.
- Requests carry `-H "X-Organization-Id: northgate-health"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `docker exec titration-pg-validate psql -U postgres -d titration -c "\dt"` | Lists `analysis_runs`, `analysis_run_blocks`, `analysis_run_outputs`, `analysis_schedules`; does not list `analysis_block_outputs` |
| 2 | `docker exec titration-pg-validate psql -U postgres -d titration -c "select analysis_id, weekday, time, time_zone, next_fire_at from analysis_schedules order by 1"` | Two rows: `pending-tests-riverside` (1, 06:30, America/Chicago) and `tests-pending-at-discharge` (1, 06:00, America/Chicago); both `next_fire_at` later than now |
| 3 | `docker exec titration-pg-validate psql -U postgres -d titration -c "\d analyses"` | No `run_at` and no `run_version` column |
| 4 | `docker exec titration-pg-validate psql -U postgres -d titration -c "select code from analysis_blocks where id='pending-tests-riverside-b1'"` | Contains `collected_ts` |
| 5 | `curl -s http://localhost:5162/analyses/tests-pending-at-discharge` | 200; no `run` field; every entry of `blocks` has `"result":null` |
| 6 | `curl -s http://localhost:5162/openapi/v1.json` | Contains a schema named `BlockResult` with properties `runId`, `ranAt`, `version`, `dataAsOf`, `parametersChanged`, `outputs` |
| 7 | Open `docs/decisions/0019-analysis-runs-execution.md` | Title starts with `# 0019 ·`; `**Status:** Proposed`; `**Date:** 2026-10-22`; sections Context, Decision, Alternatives considered, Consequences; the Decision mentions HFS, `IAnalysisDataSource`, `IAnalysisCompute`, `FOR UPDATE SKIP LOCKED`, "Interrupted", `X-Tenant-ID`, ADR 0014 and ADR 0011 |
| 8 | Open `docs/decisions/README.md` | The index has a row for 0019 |
| 9 | `git -C /home/andres/Helios/titration/.claude/worktrees/analysis-runs diff --stat origin/main -- docs/decisions/0014-titration-service.md` | Prints nothing |
| 10 | `pnpm --filter @titration/titration check` and `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | Both exit 0 |
| 11 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
