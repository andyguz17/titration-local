# Epic 05 · Data segment

Feature: `analysis-workbook` · Status: see `state.json`

## Goal

The Data segment of the Editor's list shows the views the analysis reads, as drawn in `Workbook-Editor-Data.dc.html` for the catalog part: the view's description, what it is built from, data as of, which blocks read it, its columns with their meaning, a few sample rows, Query this view and the link to the view in Explore.

## Why this is one testable unit

A person switches the list to Data, reads a view, presses Query this view and sees the new block appear out of the Document with the sample rows as its table.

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

Open: the seeded analysis's Editor, click "Data 7", at 1440 × 900 next to `docs/design/mockups/analysis/Workbook-Editor-Data.dc.html`. Ready when: the seven views list.

## Scenarios

### S1 · Read a view

- Given: the Data segment
- When: the person selects `v_pending_at_discharge`
- Then: the detail shows "View · SQL-on-FHIR", the name, "Built from Encounter, ServiceRequest and Observation by Titration. Data as of 2026-10-06 04:12 · current.", "Read by blocks 2 and 3." (the blocks whose code names the view), the link "Open in Data › Views", the columns table with Column and Meaning for the nine columns, and "Sample rows de-identified · 5 of 3,917 in the period" above five rows

### S2 · Query this view

- Given: S1
- When: the person presses Query this view
- Then: the list switches to Blocks with a new last block "v_pending_at_discharge as a table" selected, marked Not in document, with a table of the five sample rows and the meta "5 sample rows"; the Blocks count rose by one

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-data-segment` | M | `03-editor/02-blocks-and-outputs`, `01-analyses-service/07-views-catalog`, `01-analyses-service/05-block-commands` | The views list, the view detail with columns and sample rows, Query this view, the Explore link |
