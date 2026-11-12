# Validation 02 · Start from the data

Feature: `analysis-workbook` · Epic: `04-new-analysis` · Ticket: `02-start-from-the-data`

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

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900. A fresh database.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/new; click "Start from the data" | The right side shows the explanatory text, a label "Data · 0 of 7 views chosen", a link "Open Data › Views", seven checklist rows (encounters "Inpatient and observation stays · 11,482 discharges", lab_orders, lab_reports, lab_results, providers, test_catalog, v_pending_at_discharge, each with a description and a count), the note "Pick more than one and block 1 joins them on the encounter.", a form with an empty Name, Period "Q3 2026 · Jul 1 – Sep 30", Service line "All" and the button "Set it up" |
| 2 | Click "Open Data › Views" | The Shell navigates to the Explore views page (URL under the Explore group); go back |
| 3 | Press Set it up with nothing ticked | "Pick at least one view" above the list; URL unchanged |
| 4 | Tick `encounters`; press Set it up | "Name is required" under Name; URL unchanged; the label reads "1 of 7 views chosen" |
| 5 | Type "Encounters this quarter"; choose Service line "Hospital Medicine"; press Set it up | The Editor opens as a Draft "Encounters this quarter"; list head "Blocks 1" | "Data 1"; row 1 "encounters as a table" (Query) with "Not in document" and meta "5 sample rows"; the detail shows the band and a table with 5 rows and the footer "5 of 11,482 rows"; the views line reads "Service line Hospital Medicine" |
| 6 | Back to `/analyses/new`; click "Start from the data"; tick encounters, lab_orders, lab_results; name "Three views"; Set it up | The label read "3 of 7 views chosen" before pressing; the Editor opens with row 1 "encounters joined with 2 more"; "Data 3" in the list head |
| 7 | Go to `/analyses`; click Unsorted | "Three views" and "Encounters this quarter" at the top as Drafts |
| 8 | Stop the titration service; open http://localhost:5184/analyses/new; click "Start from the data" | The views area reads "Could not load the views." with Retry; start the service; press Retry: the seven views show |
| 9 | Browser console | No error |
| 10 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
