# Ticket 04 · The Data segment reads HFS

Feature: `analysis-runs` · Epic: `01-hfs-and-views` · Size: M · Depends on: `01-hfs-and-views/03-hfs-views-adapter`

## Read first

- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 6 and "States"
- `docs/design/mockups/analysis/Workbook-Editor-Data.dc.html` (the list of views, the columns table, sample rows, Query this view)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decision 2 and the Contract section; `docs/design/05-pending.md` row 98
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/analyses/DataSegment.tsx`, `ViewDetail.tsx`, `ViewRows.tsx`, `views.ts`, `AnalysisFrame.tsx` (the Data N count), `apps/web/src/stores/analyses.ts`, `apps/web/src/services/analyses/index.ts`, `AnalysisDataSegment.test.tsx`
- `apps/web/src/pages/analyses/AnalysisHead.tsx` and the unavailable notice pattern of `AnalysisFrame.tsx`

## Requirement

The Data segment shows what HFS holds, through the service:

- The list reads `Data N` with N the count from `GET /analyses/{id}/views`; one row per view with its name and description, in the order the service returns; the detail shows the description, the built-from resource type, "N rows" with tabular figures, "Data as of <date and time in the Organization's zone>", the columns table (Column, Meaning, Type as drawn), and the sample rows table titled "Sample rows · de-identified · 3 of N rows" read from the sample-rows endpoint when a view is selected. Query this view keeps adding a query block out of the Document with `select * from <view> limit 100`.
- Loading: skeleton rows in the list and the detail. Empty (`items: []`): the list reads `Data 0`, the detail reads "No views yet. Views arrive in HFS through Sources and Transforms." Unavailable (503 `hfs_unavailable`): the list keeps its last count or `Data –`, the detail reads "Views are not available right now." with a Retry button that re-reads; the Blocks segment is not affected. Other errors: "Could not load the views." with Retry.
- The store keeps `views` as `{ status, items, error, unavailable }` and `viewSample` per selected view; the OpenAPI types are regenerated, nothing typed by hand.
- The profile ("For your parameters") is not built here: nothing stands in its place (epic 06 adds it).

## Acceptance

1. Given the TPAD bundle loaded, when the Data segment opens, then `Data 7`, the seven names, and selecting `v_pending_at_discharge` shows nine columns with the seed's meanings and three sample rows with "3 of N rows", N above 1,000 with a thousands separator.
2. Given a fresh HFS, then `Data 0` and the "No views yet…" text, no error styling.
3. Given HFS stopped, then "Views are not available right now." with Retry; Retry after HFS is back shows the views; the Blocks segment keeps working meanwhile.
4. Given the page tests, then the four states (loading, loaded, empty, unavailable) render with a mocked store and the boundary test still passes.
5. Given Query this view on `encounters`, then a new query block appears out of the Document with `select * from encounters limit 100`.

## Constraints

- Only `@helios/ui` parts; no custom CSS beyond layout utilities; tokens, never hex; sentence case; tabular figures in numeric cells (ui skill).
- Pages never call HTTP; services never import React (ADR 0013).
- Copy exactly as written above (pending row 98 records it); vocabulary of rule 9: data as of, never import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The profile, weekly bars, Break down by this (epic 06).
- Open in Data › Views, Ask about it (other features; keep whatever exists today, disabled or absent as it is).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; the hex and raw-element greps of the ui skill find nothing.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No protected health information, no secrets.
- Nothing committed; the report lists the files touched.
