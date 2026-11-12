# Validation 03 · New folder, Move to… and the states

Feature: `analysis-workbook` · Epic: `02-library` · Ticket: `03-folders-and-states`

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

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900. A fresh database (the container was just created).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses; press New folder | A text field appears at the top of the folder list with Create and Cancel; no dialog |
| 2 | Press Create with the field empty | The field stays with the hint "Name is required"; the folder list is unchanged |
| 3 | Type `Quality`, press Enter | The field closes; Quality appears in the list with "0 analyses" and is selected; the right side reads "This folder has no analyses yet." with a New analysis button |
| 4 | Press New folder, type `quality`, press Create | The message "A folder with this name exists" shows under the field; press Cancel: the field closes |
| 5 | Click Unsorted; open the row menu of "Weekend discharges"; choose Move to… | A list of folders appears with Unsorted marked as current and not selectable, and Quality among the choices |
| 6 | Choose Quality | The row leaves the table; Unsorted reads "1 analysis"; Quality reads "1 analysis" |
| 7 | Click Quality | One row, "Weekend discharges" |
| 8 | Open its row menu, Move to… → Unsorted | The row leaves; Quality "0 analyses" with the empty text; Unsorted "2 analyses" |
| 9 | Stop the titration service (Ctrl+C in its terminal); reload the page | The head "Analyses" stays; the notice "The analyses service is not available. Nothing can be changed until it is back." with a Retry button; no New folder button, no search field, no row menu |
| 10 | Start the service again with the same command; wait for health `available`; press Retry | The folder list and the table are back |
| 11 | With the page open, stop the service again; open the row menu of "Pharmacy interventions" in Unsorted, Move to… → Quality | The row stays; a notice above the table shows a message (the service's or "Could not load the analyses."); the page is not blank |
| 12 | Start the service; wait for health `available`; reload the page | The notice is gone; the table lists the rows; "Pharmacy interventions" is still in Unsorted (the spec gives a failed Move to… a notice, not a Retry) |
| 13 | Browser console | No uncaught error |
| 14 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
