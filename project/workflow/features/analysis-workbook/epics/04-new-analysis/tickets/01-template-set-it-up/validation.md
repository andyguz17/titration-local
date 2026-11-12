# Validation 01 · New analysis page and the template

Feature: `analysis-workbook` · Epic: `04-new-analysis` · Ticket: `01-template-set-it-up`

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
| 1 | Open http://localhost:5184/analyses; press New analysis | The URL is `/analyses/new`; the sidebar still marks Analyses |
| 2 | Read the left list | A label "Templates 1 ready"; "Tests Pending at Discharge" selected; four more template rows each tagged "Later release"; a section "Without a template" with the row "Start from the data"; no row containing "Describe" |
| 3 | Click one of the "Later release" rows | Nothing changes; Tests Pending at Discharge stays selected |
| 4 | Read the right side | The title "Tests Pending at Discharge"; the line "Template by Titration · v1.3 · used by 14 organizations"; sections "What it answers", "What it measures", "Data it needs"; a form with Name = "Tests Pending at Discharge", Period = "Q3 2026 · Jul 1 – Sep 30", Service line = "All", and a button "Set it up" |
| 5 | Open the Period select | Options for Q1, Q2, Q3 and Q4 2026 with their date ranges |
| 6 | Open the Service line select | All, Hospital Medicine, Surgery, Cardiology, Emergency, Pediatrics, Oncology, Orthopedics |
| 7 | Clear the Name field; press Set it up | "Name is required" under the field; the URL still `/analyses/new` |
| 8 | Type "Tests Pending at Discharge" again; press Set it up | The URL becomes `/analyses/<id>/editor` with `block=`; the head shows a Draft badge and the title; the list shows 8 rows: 1 Query "Pending tests in the period" with "Not in document" and meta "Not run yet", 2 Compute "Summary measures", 3 Compute "Breakdown by service line, patient type and provider", 4 Compute "Hours to result and the never-resulted tail", 5 Chart "Weekly pending rate", 6 Compute "Top 20 tests by pending volume", 7 Commentary "Interpretation and recommended interventions", 8 Measure "Published outputs"; row 1 selected with the band and the empty result area |
| 9 | Read the views line | "Period Jul 1 – Sep 30, 2026 · Service line All · Data as of 2026-10-06 04:12" |
| 10 | Go to http://localhost:5184/analyses; click Unsorted | 3 rows, the first "Tests Pending at Discharge" with a Draft badge and "Maya Okafor" |
| 11 | Press New analysis; set Name "Cardiology pending tests", Service line "Cardiology"; Set it up | The Editor opens; the views line reads "Service line Cardiology" |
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
