# Validation 05 · Add a block after, delete, move up and down

Feature: `analysis-workbook` · Epic: `03-editor` · Ticket: `05-add-delete-move`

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

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900. A fresh database. `TPAD` as in validation 01 of this epic; `WD` = the id of `Weekend discharges` (`curl -s "http://localhost:5162/analyses?folder=unsorted"`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/TPAD; row 1 selected; click "Add block after" → Commentary | Row 2 is "Untitled commentary" (Commentary) and selected; the old "Pending tests in the period" is row 3; the list has 10 rows; the detail shows "2 · Commentary" with an empty prose area |
| 2 | Reload; read the list | Still 10 rows with "Untitled commentary" at 2 |
| 3 | Click row 2; click "Move down" | "Untitled commentary" is row 3 and selected; "Pending tests in the period" is row 2 |
| 4 | Click "Move up" twice | "Untitled commentary" is row 1 and selected; the "Move up" button is disabled |
| 5 | Click "Delete" | A confirmation box with the title "Delete block 1?", the text "“Untitled commentary” and its result are removed from this analysis. This cannot be undone.", and buttons Cancel and Delete |
| 6 | Click Cancel | The box closes; still 10 rows |
| 7 | Click "Delete", then Delete in the box | 9 rows numbered 1 to 9; row 1 "Why pending tests at discharge matter" is selected |
| 8 | Click row 9; "Add block after" → Query | Row 10 "Untitled query" selected, with "Not in document" at its right edge, meta "Not run yet", the band "Not in document · Add to document" and the empty result area "Not run yet" |
| 9 | Click "Show code" | SQL starting `select *` with `limit 100` |
| 10 | Click "Move down" | Disabled (row 10 is last) |
| 11 | Click "Delete", confirm | 9 rows; row 9 selected |
| 12 | Click row 2, "Show code", type `-- keep` at the end; click row 5; "Add block after" → Chart; click row 2 | Row 2 still "Unsaved changes" with `-- keep` in the editor; delete the new chart block (row 6) and confirm |
| 13 | Open http://localhost:5184/analyses/WD; click its only row; "Delete"; confirm | The list reads "No blocks yet" with five buttons Commentary, Query, Compute, Chart, Measure; no block selected; the detail area is empty |
| 14 | Click Compute | Row 1 "Untitled compute" selected, out of the Document, meta "Not run yet" |
| 15 | `curl -s http://localhost:5162/analyses/TPAD` | 9 blocks; `curl -s http://localhost:5162/analyses/WD`: 1 block of type compute |
| 16 | Browser console | No error |
| 17 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
