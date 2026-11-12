# Validation 02 · Break down by this

Feature: `analysis-runs` · Epic: `06-profile-and-pseudonyms` · Ticket: `02-break-down-by-this`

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

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/tests-pending-at-discharge/editor?segment=data, click `v_pending_at_discharge`, click Break down by this on the `service_line` row | The segment switches to Blocks; a new last row titled "By service_line" is selected, marked "Not in document", and reads "Running · N s" |
| 2 | Wait up to 1 minute | The row shows a data line; the detail shows the "Not in document" band as the workbook built it (the label and an "Add to document" button), a table whose columns are `service_line` and `rows`, with 7 data rows sorted by `rows` descending, and a source line naming a run |
| 3 | Show code on that block | The first line is `rows = ctx.read("v_pending_at_discharge")`; the last line is `output("by_service_line", by_service_line, title="By service_line")` |
| 4 | Click Data, click `v_pending_at_discharge`, click Break down by this on `test_code` | A new row "By test_code"; when it finishes, a table with columns `test_code` and `rows` and more than 10 data rows |
| 5 | Open http://localhost:5184/analyses/tests-pending-at-discharge/document | No section titled "By service_line" or "By test_code" |
| 6 | Back in the Editor, click Run; while it runs go to Data, click `v_pending_at_discharge`, click Break down by this on `patient_type` (or any column) | A new block "By <column>" is added and selected; its Run block button is disabled with the hint "A run is in progress"; its result reads "Not run yet" |
| 7 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
