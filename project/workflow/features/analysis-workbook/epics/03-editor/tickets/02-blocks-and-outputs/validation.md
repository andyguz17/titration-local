# Validation 02 · Block list and the selected block with its outputs

Feature: `analysis-workbook` · Epic: `03-editor` · Ticket: `02-blocks-and-outputs`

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
- `TPAD` and `PBW` as in validation 01 of this epic.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/TPAD; read the left list | Nine rows numbered 1 to 9 with type labels Commentary, Query, Compute, Compute, Compute, Chart, Compute, Commentary, Measure and titles "Why pending tests at discharge matter", "Pending tests in the period", "Summary measures", "Breakdown by service line, patient type and provider", "Hours to result and the never-resulted tail", "Weekly pending rate", "Top 20 tests by pending volume", "Interpretation and recommended interventions", "Published outputs" |
| 2 | Read the meta lines | Row 2 "3,917 rows · 0.8 s"; row 3 "8 measures · output summary"; row 6 "13 weeks · output trend"; row 8 "4 recommendations"; row 9 "4 outputs"; row 1 has no meta line |
| 3 | Read row 2's right edge | The text "Not in document"; no other row carries it |
| 4 | Read the detail | Row 1 is marked selected; the detail shows the label "1 · Commentary", the title "Why pending tests at discharge matter" and two paragraphs of prose, the first starting "A test is pending at discharge"; no frame around the detail |
| 5 | Click row 2 | The URL contains `block=`; the detail shows "2 · Query", the title, a table with 9 column headers (the first "encounter_id") and 5 rows, a footer "5 of 3,917 rows", and a source line "Output pending · run 2026-10-06 04:20 · v1.2.0 · data as of 2026-10-06 04:12" |
| 6 | Click row 6 | "6 · Chart", a line chart with an x axis of 13 weeks (W1 … W13 or week dates) and one series; a source line ending "data as of 2026-10-06 04:12" |
| 7 | Click row 9 | "9 · Measure" and four stat tiles, each with a label, a value and a unit |
| 8 | Click row 3 | Eight measures as stat tiles |
| 9 | Read the actions row of the detail | In order: "Remove from document" (row 3 is in the Document), "Add block after", "Move up", "Move down", "Delete", then an inert "Show code" toggle (spec: rendered now, wired in ticket 03), "Run block"; Run block is disabled and its hint reads "Arrives with runs"; clicking "Add block after" opens a menu with Commentary, Query, Compute, Chart, Measure (press Escape) |
| 10 | Click row 2, read its first action | "Add to document" |
| 11 | Read the detail footer; click the "›" link | It names "Summary measures"; clicking selects row 3 |
| 12 | Click "Data 7" in the list head | The list shows seven rows: encounters, lab_orders, lab_reports, lab_results, providers, test_catalog, v_pending_at_discharge; click "Blocks 9" to return |
| 13 | Open http://localhost:5184/analyses/PBW; click row 1 | Row 1's meta reads "Not run yet"; the detail shows "Not run yet" and "This block has no result. Running arrives with the engine." |
| 14 | Browser console across the steps | No error |
| 15 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
