# Epic 04 · New analysis

Feature: `analysis-workbook` · Status: see `state.json`

## Goal

New analysis is one page, as drawn in `Create.dc.html` and `Create-Data.dc.html`: Templates on the left with Tests Pending at Discharge ready and four marked Later release, and Start from the data; the template's description and Set it up on the right, or the views to pick with name, period and service line. Both create a Draft and land in the Editor with block 1 out of the Document (`Create-First.dc.html`).

## Why this is one testable unit

A person presses New analysis in the library, fills the form, lands in the Editor and finds the analysis in Unsorted.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before each command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184/analyses/new at 1440 × 900 next to `docs/design/mockups/analysis/Create.dc.html`, `Create-Data.dc.html`, `Create-First.dc.html`. Ready when: the Templates list shows Tests Pending at Discharge.

## Scenarios

### S1 · Create from the template

- Given: the New analysis page
- When: the person keeps Tests Pending at Discharge selected and presses Set it up with the defaults
- Then: the Editor opens with the Draft badge, the title "Tests Pending at Discharge", eight blocks, block 1 "Pending tests in the period" a query marked Not in document with "Not run yet"; the library's Unsorted now lists the new analysis first

### S2 · Start from the data

- Given: the New analysis page
- When: the person chooses Start from the data, ticks `encounters`, names it "Encounters this quarter", keeps the period, picks Hospital Medicine and presses Set it up
- Then: the Editor opens as a Draft with one query block "encounters as a table", Not in document, showing a table of 5 rows with "5 of 11,482 rows"; the views line reads "Service line Hospital Medicine"

### S3 · Later release

- Given: the Templates list
- When: the person looks at the four templates marked "Later release"
- Then: they are drawn as in the artboard and cannot be selected; Describe it to the Assistant is absent

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-template-set-it-up` | M | `03-editor/02-blocks-and-outputs`, `02-library/02-library-page` | The page, the Templates list, the TPAD description and Set it up |
| `02-start-from-the-data` | M | `01-template-set-it-up`, `01-analyses-service/07-views-catalog` | Start from the data: the views, the form, the landing |
