# Ticket 01 · The Data segment

Feature: `analysis-workbook` · Epic: `05-data-segment` · Size: M · Depends on: `03-editor/02-blocks-and-outputs`, `01-analyses-service/07-views-catalog`, `01-analyses-service/05-block-commands`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 6 (the catalog part only); `docs/design/05-pending.md` rows 17, 48
- `docs/design/mockups/analysis/Workbook-Editor-Data.dc.html`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract (`View`, `GetViewSampleRows`, `AddBlock` with `viewId`), Decision 6
- `apps/web/src/pages/analyses/`, `apps/web/src/stores/analyses.ts`, `apps/web/src/services/analyses/index.ts`, `apps/web/src/shell/entries.ts`
- `packages/ui/src/components/table/`, `block/block.tsx` (`BlockTable`), `list-detail/`

## Requirement

The Data segment replaces the plain list of ticket 03-02 with the catalog part of `Workbook-Editor-Data.dc.html`:

- The list, under "Data N": one row per view the analysis reads (name, description, row count as drawn: "Ordering providers, pseudonymous · 612 providers"); selecting one shows its detail; `?segment=data` opens the segment and `?view=<id>` selects a view.
- The detail: the label "View · SQL-on-FHIR", the name, the sentence "Built from <builtFrom> by Titration. Data as of <date and time in the 2026-10-06 04:12 style> · current.", "Read by blocks <numbers>." listing the blocks whose code contains the view name (none: "Not read by any block yet."), the link "Open in Data › Views" to the Shell's Explore views entry (pending rows 17 and 48), the columns table (Column, Meaning) for every column, then "Sample rows de-identified · <n> of <rowCount> in the period" above a `BlockTable` with the sample rows loaded on selection through `getViewSampleRows` (skeleton while loading, "Could not load the sample rows." with Retry on failure).
- "Ask about it", "For your parameters", "Break down by this", the filled and most-common columns and the weekly bars are not rendered (they belong to `analysis-runs` and `analysis-assistant`: absent, not disabled, as they are not buttons of this feature).
- Query this view: a button in the detail head; pressing it calls the store's `addBlock("query", afterBlockId = the last block, viewId)`, switches the segment to Blocks and selects the new block; the explanatory sentence under the head as drawn: "Query this view adds the next block, marked Not in document until you add it."
- Sample rows and the catalog come from the service; nothing is computed in the browser.

## Acceptance

1. Given "Data 7" pressed on the seeded analysis, then seven rows with names, descriptions and counts; selecting `v_pending_at_discharge` shows the label, "Built from Encounter, ServiceRequest and Observation by Titration. Data as of 2026-10-06 04:12 · current.", "Read by blocks 2 and 3." (if block 3's code names the view; otherwise the numbers the seed yields), the Explore link, nine column rows and "Sample rows de-identified · 5 of 3,917 in the period" above a five-row table.
2. Given `providers` selected, then its sample rows show pseudonymous provider names and "5 of 612".
3. Given Query this view on `v_pending_at_discharge`, then the list shows Blocks 10, block 10 "v_pending_at_discharge as a table" selected, out of the Document, with the band and the five-row table, meta "5 sample rows"; a reload keeps it.
4. Given `/analyses/<id>/editor?segment=data&view=providers`, then the Data segment opens with providers selected.
5. Given the service stopped after the page loaded, when a view is selected, then "Could not load the sample rows." with Retry.

## Constraints

- From ticket 02-library/01: `View` and `ViewSampleRows` are hand-written types in `apps/web/src/services/titration/index.ts` because the service had no View schema then; now that `01-analyses-service/07-views-catalog` publishes it, replace them with the generated `Schemas[...]` aliases (ADR 0015: never by hand).
- Build only the catalog part of the artboard; the profile parts are out (rule 10 and the feature brief's scope).
- Texts exactly as above; "de-identified" as drawn; vocabulary rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The "For your parameters" profile, Break down by this, Ask about it.
- Editing which views the analysis reads.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: page tests for the list, the detail sentences, "Read by blocks", the sample table, Query this view and the error state (mocked store).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
