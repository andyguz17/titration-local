# Epic 06 · Document

Feature: `analysis-workbook` · Status: see `state.json`

## Goal

The same analysis reads as a Document, as drawn in `Workbook-Document.dc.html` with the index on the left (pending row 21): the source line, one section per block in the Document in order, no code, Edit on hover that opens the Editor at that block. A published analysis opens as the Document by default and a draft as the Editor.

## Why this is one testable unit

A person presses Document, scrolls and clicks the index, hovers a section and presses Edit, and opens a published and a draft analysis from the library to see which view each lands on.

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

Open: http://localhost:5184/analyses, "Pending at discharge", "Tests Pending at Discharge", at 1440 × 900 next to `docs/design/mockups/analysis/Workbook-Document.dc.html`. Ready when: the Document shows.

## Scenarios

### S1 · Read the Document

- Given: the seeded analysis
- When: the person opens it from the library
- Then: the Document view opens (it is published): the head with the badge, the title and the disabled buttons; the segmented control with Document pressed; the source line "Tests Pending at Discharge · v1.2.0 · run 2026-10-06 04:20 · data as of 2026-10-06 04:12"; the index on the left with the eight in-document blocks; eight sections in order with their titles and content (prose, measures, tables, the chart) and no code anywhere; block 2 (out of the Document) is absent

### S2 · Edit on hover

- Given: S1
- When: the person hovers the "Weekly pending rate" section and presses Edit
- Then: the Editor opens with block 6 selected

### S3 · Default by state

- Given: the library
- When: the person opens "Pending by Weekday" (a draft) and then "Tests Pending at Discharge" (published)
- Then: the draft opens in the Editor and the published one in the Document; the segmented control switches either way

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-document-view` | M | `03-editor/02-blocks-and-outputs` | The route, the reading page, the index, the sections, the source line |
| `02-edit-on-hover-and-default-view` | S | `01-document-view` | Edit on hover, the default view by lifecycle, the segmented switch |
