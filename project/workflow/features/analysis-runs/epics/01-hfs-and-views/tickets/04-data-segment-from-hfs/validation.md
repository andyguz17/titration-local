# Validation 04 · The Data segment reads HFS

Feature: `analysis-runs` · Epic: `01-hfs-and-views` · Ticket: `04-data-segment-from-hfs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-runs`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5486:5432 -d postgres:17
# HFS standalone: the exact `docker run` of services/titration/README.md, section "HFS", with --name titration-hfs-validate and host port 5171
pnpm install --frozen-lockfile
pnpm --filter @titration/fhir-load generate --out packages/fhir-load/out
pnpm --filter @titration/fhir-load load packages/fhir-load/out --url http://localhost:5171 --organization northgate-health
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5486;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5171 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"` and `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop is running; ports 5486, 5171, 5162, 5184 free.
- Browser window 1440 × 900.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/tests-pending-at-discharge/editor?segment=data | The list head reads `Data 7`; rows named `v_pending_at_discharge`, `encounters`, `lab_orders`, `lab_results`, `lab_reports`, `test_catalog`, `providers` |
| 2 | Click `v_pending_at_discharge` | The detail shows its description, "Data as of" followed by a date and time, a rows figure above 1,000 with a thousands separator, a columns table with 9 rows whose first three are `encounter_id`, `discharge_ts`, `service_line` and whose Meaning cells are filled, and a table titled starting "Sample rows · de-identified · 3 of" with exactly 3 data rows |
| 3 | Click Query this view | A new block appears in the Blocks segment, out of the Document, with the code `select * from v_pending_at_discharge limit 100` |
| 4 | `docker stop titration-hfs-validate`; reload the Data segment URL of step 1 | The detail reads "Views are not available right now." with a Retry button; no browser console error other than failed network requests |
| 5 | Click Blocks | The block list renders its rows (the analysis still opens) |
| 6 | `docker start titration-hfs-validate`; wait until `curl -s http://localhost:5171/health` answers 200; click Data, then Retry | The 7 views are listed again |
| 7 | `docker rm -f titration-hfs-validate`; start HFS again with the README command (same name and port) without loading data; wait for its health; reload the Data segment | `Data 0` and the text "No views yet. Views arrive in HFS through Sources and Transforms."; nothing styled as an error |
| 8 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |
| 9 | `grep -rnE "#[0-9a-fA-F]{6}" apps/web/src --exclude=theme.css` (theme.css holds the colour tokens) | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate titration-hfs-validate
```
