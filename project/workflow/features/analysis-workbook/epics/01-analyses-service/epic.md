# Epic 01 · Analyses service

Feature: `analysis-workbook` · Status: see `state.json`

## Goal

`services/titration` keeps analyses in its own PostgreSQL database: folders, analyses, blocks with their stored outputs, the clinical draft state and the views with sample rows, seeded with the Northgate sample. Every action of the workbook has an HTTP endpoint named after it, and Home's "Needs review" row and recent analyses now come from these tables.

## Why this is one testable unit

A person starts PostgreSQL and the service, reads the sample over HTTP with curl, creates an analysis, adds and moves blocks, approves the clinical draft, and watches the rows change in the database and on Home's endpoints. No page is needed.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook` (PowerShell: set the variable with `$env:ConnectionStrings__titration = "..."` before the dev command). Docker Desktop must be running; port 5484 is the one this machine keeps free for Titration validations.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
```

Open: http://localhost:5162/health. Ready when: it answers 200 with `"database":"available"`.

Under Aspire (`cd apphost && aspire run`, only with OviGen stopped because it binds 3000 and 5174): the `postgres` resource now also carries the `titration` database and the `titration` resource waits for it.

## Scenarios

### S1 · The sample is there

- Given: the service running with the database
- When: the person calls `GET http://localhost:5162/analyses/folders` and `GET http://localhost:5162/analyses?folder=<id of "Pending at discharge">`
- Then: folders are Unsorted (2 analyses), Antimicrobial stewardship, Emergency department, Pending at discharge (5, kept by Maya Okafor, used by 2 reports and 1 hook), Point of care, Readmissions; the folder lists the five analyses with `Tests Pending at Discharge` first as `published` v1.2.0 by Maya Okafor

### S2 · An analysis with its stored run

- Given: S1
- When: the person calls `GET /analyses/<id of Tests Pending at Discharge>`
- Then: nine blocks in order; block 1 is a commentary with `clinicalDraft.state` `needs-review`; block 2 is a query with `inDocument` false, summary "3,917 rows · 0.8 s" and a table output of 5 rows and `totalRows` 3917; block 6 is a chart whose output carries a `chart` spec with 13 points; `run.version` is "v1.2.0"

### S3 · Create, add, move, delete

- Given: S1
- When: the person posts to `/analyses/from-template` with the TPAD defaults and an `Idempotency-Key`, then adds a commentary block after block 1, moves it down, takes it out of the Document and deletes it
- Then: the new analysis is a `draft` in Unsorted with eight blocks, block 1 a query out of the Document and no `summary`; after each command the answer carries the whole analysis renumbered; the same `Idempotency-Key` posted again answers 200 with the same analysis id

### S4 · The clinical draft

- Given: S2
- When: the person posts `.../clinical-draft/request-changes` on block 1, then `.../approve`
- Then: after the first call `clinicalDraft.state` is `changes-requested` with `requestedBy` "Maya Okafor" and a `requestedAt`; after the second `clinicalDraft` is null and the summary's `clinicalDrafts` is 0; a third call answers 409 `no-clinical-draft`

### S5 · Views

- Given: S1
- When: the person calls `GET /analyses/views` and `GET /analyses/views/v_pending_at_discharge/sample`
- Then: seven views by name; the sample has 9 columns, 5 rows and `totalRows` 3917

### S6 · Home reads from here

- Given: S1
- When: the person calls `GET /home/attention` and `GET /home/recent`, approves the clinical draft, and calls them again
- Then: before, attention has one "Needs review" row naming `Tests Pending at Discharge` and recent lists analyses by `updatedAt`; after, the "Needs review" row is gone

### S7 · Without the database

- Given: the service started without `ConnectionStrings__titration`, or with the container stopped
- When: the person calls `/health`, `/analyses/folders` and `/home/attention`
- Then: health answers 200 with no `database` field (not configured) or `"database":"unavailable"` (stopped); the other two answer 503 `{ code: "database-unavailable" }`; the log has `titration.database` lines and never a password

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-postgres` | L | none | Database `titration` under Aspire, connection string, migration runner, health and 503 |
| `02-schema-and-seed` | M | `01-postgres` | Tables for folders, analyses, blocks, outputs, views, idempotency keys; the Northgate seed |
| `03-library-handlers` | M | `02-schema-and-seed` | ListFolders, CreateFolder, ListAnalysesInFolder, MoveAnalysis, idempotency |
| `04-analysis-read-and-create` | M | `02-schema-and-seed` | GetAnalysis, CreateAnalysisFromTemplate, CreateAnalysisFromData |
| `05-block-commands` | M | `04-analysis-read-and-create` | AddBlock, DeleteBlock, MoveBlock, SetBlockInDocument |
| `06-clinical-draft-commands` | S | `04-analysis-read-and-create` | ApproveClinicalDraft, RequestClinicalDraftChanges |
| `07-views-catalog` | S | `02-schema-and-seed` | ListViews, GetViewSampleRows |
| `08-home-reads-analyses` | M | `04-analysis-read-and-create`, `06-clinical-draft-commands` | Home's Needs review row and recent analyses read from the Analyses tables |
