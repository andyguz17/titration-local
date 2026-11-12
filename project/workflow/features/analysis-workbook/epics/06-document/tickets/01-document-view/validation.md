# Validation 01 · The Document view

Feature: `analysis-workbook` · Epic: `06-document` · Ticket: `01-document-view`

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

- Docker Desktop running; ports 5484, 5162 and 5184 free. Browser at 1440 × 900. A fresh database. `TPAD` = the id of `Tests Pending at Discharge`; `WD` = the id of `Weekend discharges`; `B3` = the id of TPAD's block 3.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/analyses/TPAD/document | The head with the Published badge and the title; the segmented control with Document pressed; the source line "Tests Pending at Discharge · v1.2.0 · run 2026-10-06 04:20 · data as of 2026-10-06 04:12" |
| 2 | Read the index on the left | Eight entries in order: "Why pending tests at discharge matter", "Summary measures", "Breakdown by service line, patient type and provider", "Hours to result and the never-resulted tail", "Weekly pending rate", "Top 20 tests by pending volume", "Interpretation and recommended interventions", "Published outputs"; no "Pending tests in the period" |
| 3 | Read the column top to bottom | Eight sections with those headings and, in order: two paragraphs; eight stat tiles; a table; a table; a line chart; a table of 20 rows; prose with four recommendations; four stat tiles |
| 4 | Search the page text for "Show code", "select", "output(" and "Run block" | None present |
| 5 | Scroll to "Weekly pending rate" | The index marks that entry; click "Published outputs" in the index: the page scrolls to the last section |
| 6 | `curl -s -X POST http://localhost:5162/analyses/TPAD/blocks/B3/document -H "Content-Type: application/json" -d '{"inDocument":false}'`; reload the page | Seven index entries and seven sections; "Summary measures" absent; restore with `{"inDocument":true}` |
| 7 | Open http://localhost:5184/analyses/WD/document | The source line "Weekend discharges · not run yet"; the text "Nothing in the Document yet. Add blocks to it from the Editor." with a link; clicking the link opens the Editor |
| 8 | Open http://localhost:5184/analyses/TPAD/editor, click row 1, "Show code", press Ctrl+End, press Enter twice (a blank line starts a markdown paragraph) and type `Unsaved paragraph.`; click Document in the segmented control | The first section shows a third paragraph "Unsaved paragraph."; the head shows "Unsaved changes" |
| 9 | Reload (confirm the leave prompt) | The first section has two paragraphs; no "Unsaved changes" |
| 10 | Stop the titration service; reload | "The analyses service is not available. Nothing can be changed until it is back." with Retry; start the service; Retry restores the Document |
| 11 | Browser console | No error (the `/favicon.ico` 404 is a known existing issue, see the brief) |
| 12 | `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
docker rm -f titration-pg-validate
```
