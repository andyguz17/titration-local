# Epic 02 · Library

Feature: `analysis-workbook` · Status: see `state.json`

## Goal

Analyses in the sidebar opens the hospital's library as drawn in `Main.dc.html`: folders on the left with a search and New folder, Unsorted for the rest, the selected folder's head with its counts, the status filter and the table of analyses (Analysis, Status, Owner, Updated) with Move to… on each row. Empty, loading, error and unavailable states look as the brief says.

## Why this is one testable unit

A person opens http://localhost:5184/analyses next to the artboard, clicks folders, searches, creates a folder, moves an analysis and stops the service to see the notices. Everything is visible on one page.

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

Open: http://localhost:5184/analyses at 1440 × 900, next to `docs/design/mockups/analysis/Main.dc.html`. Ready when: the folder list shows Unsorted and five folders.

## Scenarios

### S1 · Browse the library

- Given: both servers running
- When: the person opens Analyses and selects "Pending at discharge"
- Then: the left list shows Unsorted (2 analyses) and the five folders with their counts; the head reads "Pending at discharge · 5 analyses · kept by Maya Okafor · also here: 2 reports and 1 hook use these analyses"; the filter reads All 5 · Draft 2 · Validated 1 · Published 2 · Deprecated; the table lists the five analyses with their status badge, owner and a relative updated time, "Tests Pending at Discharge" first

### S2 · Search

- Given: S1
- When: the person types "pending" in the search
- Then: the folder list keeps only the folders whose name or whose analyses match, and the table keeps only the matching analyses; clearing the search restores both

### S3 · New folder and Move to…

- Given: S1
- When: the person presses New folder, types "Quality" and confirms, then opens the row menu of "Weekend discharges" in Unsorted and chooses Move to… → Quality
- Then: Quality appears in the list with 0 then 1 analyses, Unsorted drops to 1, and selecting Quality shows the moved analysis

### S4 · States

- Given: S1
- When: the person selects Quality after moving its analysis back to Unsorted, then stops the titration service and reloads
- Then: the empty folder says "This folder has no analyses yet." with a New analysis button; after the stop, the page keeps its head and shows "The analyses service is not available. Nothing can be changed until it is back." with Retry, and New folder is absent; starting the service and pressing Retry restores the list

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-service-and-store` | M | `01-analyses-service/03-library-handlers`, `01-analyses-service/04-analysis-read-and-create` | `services/analyses/` typed functions over the generated types, the `analyses` store |
| `02-library-page` | M | `01-service-and-store` | Folders, head, status filter, table, search |
| `03-folders-and-states` | M | `02-library-page` | New folder, Move to…, empty, loading, error and unavailable |
