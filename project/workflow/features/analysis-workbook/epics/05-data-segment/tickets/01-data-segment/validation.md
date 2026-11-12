# Validation 01 · The Data segment

Feature: `analysis-workbook` · Epic: `05-data-segment` · Ticket: `01-data-segment`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before each command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:5162/health` has `"database":"available"` and `GET http://localhost:5184/` answers 200.

## Preconditions

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900. A fresh database. `TPAD` = the id of `Tests Pending at Discharge`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/TPAD; click "Data 7" | Seven rows: encounters, lab_orders, lab_reports, lab_results, providers, test_catalog, v_pending_at_discharge, each with a description and a count (providers: "612 providers" or "612 rows") |
| 2 | Click `v_pending_at_discharge` | The detail shows "View · SQL-on-FHIR", the name, "Built from Encounter, ServiceRequest and Observation by Titration. Data as of 2026-10-06 04:12 · current.", a sentence starting "Read by blocks" naming at least block 2, a link "Open in Data › Views", a button "Query this view", the sentence "Query this view adds the next block, marked Not in document until you add it." |
| 3 | Read further down | A table with headers Column and Meaning and nine rows, the first "encounter_id"; then "Sample rows de-identified · 5 of 3,917 in the period" above a table of 5 rows |
| 4 | Read the detail for anything else | No "Ask about it", no "For your parameters", no "Break down by this" |
| 5 | Click `providers` | "5 of 612" in the sample label; five rows whose provider names look like pseudonyms (no real-looking full names beyond the sample pattern) |
| 6 | Click "Open in Data › Views" | The Shell navigates to the Explore views page; go back |
| 7 | Back on `v_pending_at_discharge`, press "Query this view" | The list switches to Blocks with "Blocks 10"; row 10 "v_pending_at_discharge as a table" (Query) selected with "Not in document" and meta "5 sample rows"; the detail shows the band and a 5-row table with "5 of 3,917 rows" |
| 8 | Reload | Still 10 blocks with row 10 as in step 7 |
| 9 | Open http://localhost:5184/analyses/TPAD/editor?segment=data&view=providers | The Data segment is open with providers selected |
| 10 | Stop the titration service; click `encounters` | "Could not load the sample rows." with Retry in the sample area; start the service; press Retry: five rows |
| 11 | `curl -s -X DELETE http://localhost:5162/analyses/TPAD/blocks/<id of block 10 from curl -s http://localhost:5162/analyses/TPAD>` | 200 with 9 blocks |
| 12 | Browser console | No error |
| 13 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
