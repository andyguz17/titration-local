# Validation 06 · Run and Run block handlers

Feature: `analysis-runs` · Epic: `02-run-engine` · Ticket: `06-run-and-run-block-handlers`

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

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -X POST $H -H "Idempotency-Key: v6-a" -d '{}' $A/runs` | 202; `status` `queued`; `kind` `analysis`; `trigger` `person`; `triggeredBy` non-empty; `version` `v1.2.0`; `parameters.periodStart` `2026-07-01`; `blocks` has 9 entries each with a non-empty `code`. Note the `id` as RUN1 |
| 2 | `curl -s -X POST $H -H "Idempotency-Key: v6-b" -d '{}' $A/runs` within 10 seconds | 409 with `"code":"run_in_progress"` |
| 3 | `curl -s -X POST $H -H "Idempotency-Key: v6-a" -d '{}' $A/runs` | 202 with `id` equal to RUN1 |
| 4 | Poll `curl -s $H $A/runs/RUN1` every 10 seconds for up to 3 minutes | Reaches `"status":"ok"`; `durationMs` above 0; `dataAsOf` an instant; `outputs` includes names `pending`, `summary`, `by_provider`, `trend`, `tail`, `top_tests` and one with `"kind":"chart"` |
| 5 | `curl -s -X POST $H -H "Idempotency-Key: v6-c" -d '{"blocks":[{"id":"tests-pending-at-discharge-b2","code":"select collected_ts from v_pending_at_discharge"}]}' $A/runs`; poll as in step 4 | 202; the block with `blockId` `tests-pending-at-discharge-b2` has that `code`; the run reaches `failed`; that block's `reason` starts `Failed:` and mentions `collected_ts`; the blocks after it read `not_run` |
| 6 | `curl -s -X POST $H -H "Idempotency-Key: v6-d" -d '{"blockId":"tests-pending-at-discharge-b3"}' $A/runs`; poll as in step 4 | 202 with `"kind":"block"` and exactly one entry in `blocks`; reaches `ok` with a `summary` output. Note the `id` as RUN2 |
| 7 | `curl -s $H $A` | 200; the block `tests-pending-at-discharge-b3` has `result.runId` equal to RUN2 and `result.outputs` with `summary`; the block `tests-pending-at-discharge-b2` has `result.runId` equal to RUN1 |
| 8 | `curl -s -w "\n%{http_code}" $H $A/runs/run_nope` | Body `"code":"run_not_found"`; `404` |
| 9 | `curl -s -o /dev/null -w "%{http_code}" -H "X-Organization-Id: other-org" $A/runs/RUN1` | `404`, or `400` with code `invalid_organization` (the development guard rejects any Organization but the configured one); never `200` |
| 10 | `docker stop titration-hfs-validate`; wait 20 seconds; `curl -s -w "\n%{http_code}" -X POST $H -H "Idempotency-Key: v6-e" -d '{}' $A/runs` | `"code":"hfs_unavailable"`; `503` |
| 11 | `docker start titration-hfs-validate`; `curl -s http://localhost:5162/openapi/v1.json` | Contains operation ids `RunAnalysis`, `RunBlock`, `GetRun` and a schema `Run` |
| 12 | Read the service console output | Lines for created runs carry the Organization, analysis and run ids and `kind`; no line contains `select` |
| 13 | `pnpm --filter @titration/titration check` and `dotnet test -nologo --filter "FullyQualifiedName!~Transforms"` run inside `services/titration` (the Transforms container tests need Linux cgroup v2 and failed on Windows before this feature; excluded here on the person's instruction) | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
