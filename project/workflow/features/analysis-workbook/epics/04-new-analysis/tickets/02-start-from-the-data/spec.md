# Ticket 02 · Start from the data

Feature: `analysis-workbook` · Epic: `04-new-analysis` · Size: M · Depends on: `04-new-analysis/01-template-set-it-up`, `01-analyses-service/07-views-catalog`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 2; `docs/design/05-pending.md` rows 17, 48 (the Explore target)
- `docs/design/mockups/analysis/Create-Data.dc.html`, `Create-First.dc.html`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract (`ListViews`, `CreateAnalysisFromData`, the from-data block)
- `apps/web/src/pages/analyses/` (the New analysis page), `apps/web/src/stores/analyses.ts`, `apps/web/src/services/analyses/index.ts`, `apps/web/src/shell/entries.ts` (the Explore entries for the link)
- `packages/ui/src/components/plan/checklist.tsx` (`Checklist` for the picked views)

## Requirement

The detail of "Start from the data" on the New analysis page, as drawn in `Create-Data.dc.html`:

- The explanatory text as drawn; the label "Data · N of M views chosen" (M the catalog size, 7 with the seed) with the link "Open Data › Views" to the Explore views entry of the Shell (the entry that exists under Explore; pending rows 17 and 48); the views as a checklist, each with its name, its description and its row count ("11,482 discharges" for encounters as drawn, "N rows" otherwise); the note "Pick more than one and block 1 joins them on the encounter."; the "Set it up" form: Name (empty, required), Period (same select as the template), Service line (same select), button "Set it up".
- Set it up with at least one view calls `createFromData(viewIds, title, period, serviceLine)` and navigates to the Editor with block 1 selected; no view ticked shows "Pick at least one view" above the list and does not call; name blank shows "Name is required".
- Views load from `listViews()` through the store (`views` section with the usual statuses); loading shows skeleton rows; a failure shows "Could not load the views." with Retry in the list area.

## Acceptance

1. Given "Start from the data" selected, then the label reads "Data · 0 of 7 views chosen", seven views with names, descriptions and counts, the link to Explore, the empty Name field, Period and Service line with the defaults.
2. Given `encounters` ticked, name "Encounters this quarter", Service line "Hospital Medicine", when Set it up, then the Editor opens as a Draft with one block "encounters as a table", a query out of the Document, meta "5 sample rows", a table of 5 rows with "5 of 11,482 rows", and the views line reads "Service line Hospital Medicine"; Blocks 1 | Data 1 in the list head.
3. Given three views ticked, then the label reads "3 of 7 views chosen" and the created block is titled "<first> joined with 2 more".
4. Given no view ticked and Set it up, then "Pick at least one view" and no navigation; given no name, "Name is required".
5. Given the titration service stopped before opening the page, then the views area shows "Could not load the views." with Retry.

## Constraints

- Build only what `Create-Data.dc.html` draws; the Explore link goes to the existing Shell entry, no new page.
- Vocabulary: data as of, receiving (never import or sync) if any text mentions data freshness.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Describe it to the Assistant; the view profile ("For your parameters"); creating views.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: page tests for the checklist, the counts label, the two validations, the navigation and the error state (mocked store).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
