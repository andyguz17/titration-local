# Epic 05 · Schedule and Home

Feature: `analysis-runs` · Status: see `state.json`

## Goal

Scheduled runs fire by themselves: when a published analysis's schedule is due, the loop creates a run with the trigger "schedule", it executes like any other and appears in Runs. Home's Coming up lists the next scheduled runs with their last outcome and Needs you lists the failed scheduled runs, both read from real rows instead of the fixed sample text.

## Why this is one testable unit

A person makes a schedule due with one SQL statement, watches the run appear in Runs with the trigger "Schedule", sees Home's Coming up move to the next Monday with "last run ok", breaks the Riverside analysis's schedule (it is seeded broken) and sees "Run failed" in Needs you, re-runs it fixed and sees the row disappear.

## Start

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

Open: http://localhost:5184 (Home) and http://localhost:5184/analyses/tests-pending-at-discharge/runs at 1440 × 900. Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`. `PSQL` means `docker exec titration-pg-validate psql -U postgres -d titration -c`.

## Scenarios

### S1 · The schedule fires

- Given: the seeded schedule of Tests Pending at Discharge
- When: `PSQL "update analysis_schedules set next_fire_at = now() where analysis_id='tests-pending-at-discharge'"` and the person waits
- Then: within 10 seconds a new run appears first in Runs with the trigger "Schedule", it runs and ends ok; the schedule line's next time is the following Monday 06:00 America/Chicago; no second run is created for the same slot

### S2 · Coming up

- Given: S1 finished
- When: the person opens Home
- Then: Coming up lists "Tests Pending at Discharge" at next Monday 06:00 with "last run ok" and "Pending Tests · Riverside" at next Monday 06:30 with "never run"; the CDS sample row stays as it was

### S3 · A failed scheduled run in Needs you

- Given: `PSQL "update analysis_schedules set next_fire_at = now() where analysis_id='pending-tests-riverside'"` (its first block is seeded to reference a column that does not exist)
- When: the run finishes failed and the person opens Home
- Then: Needs you shows "Run failed" with the text "Monday run of Pending Tests · Riverside failed", the reason mentioning `collected_ts`, and the button Open run that opens that run's detail; Coming up shows Riverside with "last run failed"

### S4 · The row clears

- Given: S3
- When: the person opens Riverside's Editor, fixes block 1's code (`select * from v_pending_at_discharge limit 100`), presses Run and it ends ok
- Then: Home's Needs you no longer shows the Riverside row and Coming up reads "last run ok"

### S5 · Draft analyses do not fire

- Given: a schedule row inserted by SQL for `pending-by-weekday` (a draft) due now
- When: the person waits 10 seconds
- Then: no run is created for it and `next_fire_at` moved to the next slot

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-schedule-firing` | M | epic 04 | The schedule scan in the worker loop, the daylight-saving rule, published only, one run per slot |
| `02-home-reads-runs` | M | 01 | Home's upcoming and "run failed" attention rows from schedules and runs; the samples for Analysis removed |
