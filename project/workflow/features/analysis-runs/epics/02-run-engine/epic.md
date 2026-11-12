# Epic 02 · Run engine

Feature: `analysis-runs` · Status: see `state.json`

## Goal

The service can run an analysis: a run is created, a worker picks it up, executes the blocks in order (SQL in HFS, Python with pandas in the isolated runtime, charts validated against the `ChartSpec` schema, measures as values), records every block's code, outcome and outputs, and the run ends ok or failed with a stable reason. Interrupted runs are swept to failed. ADR 0019 records the engine and the execution mechanism. Everything is observable through the API: no page changes yet.

## Why this is one testable unit

A person creates a run with one `curl`, reads it back until it finishes, and sees the outputs of the TPAD blocks (tables, measures, a chart) with their source facts; breaks a query and sees the run fail at that block with HFS's reason and the later blocks "Not run"; kills the service mid-run and sees the run swept to "Interrupted" after restart. `/health` shows the worker ticking.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
# HFS standalone: the exact `docker run` of services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health
docker build -t titration-analysis-runtime:1 -f services/titration/Titration.Infrastructure/Analyses/Runtime/Dockerfile services/titration
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev
```

Open: a terminal with `curl`; every request carries `-H "X-Organization-Id: northgate-health"`. Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and a `runs.workerLastTickAt` instant.

## Scenarios

### S1 · Run the analysis through the API

- Given: the TPAD data loaded and the runtime image built
- When: `curl -s -X POST -H "Idempotency-Key: s1-$(date +%s)" -H "Content-Type: application/json" -d '{}' http://localhost:5162/analyses/tests-pending-at-discharge/runs`, then `GET …/runs/<id>` every 2 seconds
- Then: 202 with `"status":"queued"`; the run becomes `running` with blocks turning `ok` in order; within 3 minutes `"status":"ok"`, `durationMs` set, `dataAsOf` an instant, `version` `v1.2.0`, `parameters` the analysis's period and service line, and `outputs` holding a table for block 2, measures for block 3, tables for 4, 5 and 7, a chart for 6 and measures for 9, each with the block's code recorded on the run

### S2 · A block fails

- Given: S1
- When: a run is created with `{"blocks":[{"id":"tests-pending-at-discharge-b2","code":"select collected_ts from v_pending_at_discharge"}]}`
- Then: the run ends `failed`; block 2 is `failed` with a one-line `reason` mentioning `collected_ts`; blocks 3 to 9 are `not_run` with reason `Not run · stopped after block 2 failed`; block 1 (commentary) is `ok` without outputs

### S3 · Run one block

- Given: S1 finished ok
- When: `{"blockId":"tests-pending-at-discharge-b3"}` is posted
- Then: the run has `"kind":"block"`, only block 3 in `blocks`, it reads block 2's latest output, and `GET /analyses/tests-pending-at-discharge` shows block 3's `result.runId` equal to this run and block 2's unchanged

### S4 · Interrupted

- Given: a run just created
- When: the service process is killed while the run is `running` and started again
- Then: within 2 minutes the run reads `failed` with reason `Interrupted`; no run stays `running`; a new run can be created

### S5 · One at a time

- Given: a run `queued` or `running`
- When: a second `POST …/runs` arrives
- Then: 409 `run_in_progress`; replaying the first POST with its same `Idempotency-Key` answers the same run

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-adr-and-run-schema` | M | epic 01 | ADR 0019; migration `008`: runs, run blocks, run outputs, schedules; the sample outputs retired; `GET /analyses/{id}` reads results from runs |
| `02-run-worker` | L | 01 | The hosted worker: claim, lease, guarded writes, sweep, health fields; executes a run whose blocks are all commentary end to end |
| `03-query-blocks` | M | 02 | Query blocks run in HFS with parameters bound; outputs as tables; failure reasons |
| `04-analysis-compute-runtime` | M | 01 | `IAnalysisCompute`, the analysis image with pandas, the binding, limits, conformance suite |
| `05-compute-chart-and-measure-blocks` | L | 03, 04 | Compute and measure blocks through the runtime; chart blocks validated; `output()` kinds |
| `06-run-and-run-block-handlers` | M | 05 | `RunAnalysis`, `RunBlock`, `GetRun` endpoints with idempotency and the one-active-run rule |
