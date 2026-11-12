# Validation 02 · Library page

Feature: `analysis-workbook` · Epic: `02-library` · Ticket: `02-library-page`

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

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses | The page head reads "Analyses"; a New analysis button; the sidebar marks Analyses under Work |
| 2 | Read the left list | A search field; a label starting with "Folders"; rows in order: Unsorted "2 analyses", Antimicrobial stewardship "1 analysis", Emergency department "1 analysis", Pending at discharge "5 analyses", Point of care "1 analysis", Readmissions "1 analysis"; Antimicrobial stewardship is marked selected |
| 3 | Click "Pending at discharge" | The head reads "Pending at discharge · 5 analyses · kept by Maya Okafor · also here: 2 reports and 1 hook use these analyses" |
| 4 | Read the filter | A square segmented control with All 5, Draft 2, Validated 1, Published 2, Deprecated 0; All pressed |
| 5 | Read the table | Column headers Analysis, Status, Owner, Updated; 5 rows; the first "Tests Pending at Discharge" with "Which discharges leave with tests still pending" under it, a Published badge, "Maya Okafor" and an Updated cell that ends with "ago" or is a date; the rows include "Pending Tests · Riverside" (Published, Daniel Reyes), "Send-out Results After Discharge" (Validated), "Pending by Weekday" (Draft), "ED Prolonged TAT Orders" (Draft) |
| 6 | Click Draft in the filter | 2 rows: Pending by Weekday, ED Prolonged TAT Orders; click All: 5 rows |
| 7 | Click Unsorted | The head shows the Unsorted explanatory text (it contains "Folders are yours"); 2 rows: Weekend discharges, Pharmacy interventions |
| 8 | Type `riverside` in the search | The folder list shows only Pending at discharge "1 analysis"; the table shows only "Pending Tests · Riverside" |
| 9 | Clear the search | The six folder rows and the selected folder's rows are back |
| 10 | Type `pharmacy` | Only Unsorted "1 analysis" in the folder list; only "Pharmacy interventions" in the table |
| 11 | Reload the page and take a snapshot during the first 300 ms, or throttle the network to Slow 3G and reload | The list and the table areas show skeleton placeholders; no full-page spinner |
| 12 | Hover the title "Tests Pending at Discharge" | It is a link whose href ends with `/analyses/<id>` |
| 13 | Browser console | No error |
| 14 | `grep -rn "#[0-9a-fA-F]\{3,6\}\b" apps/web/src/pages/analyses/` and `grep -rn "<button\|<input\|<table" apps/web/src/pages/analyses/` | No matches |
| 15 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
