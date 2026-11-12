# Ticket 03 · New folder, Move to… and the states

Feature: `analysis-workbook` · Epic: `02-library` · Size: M · Depends on: `02-library/02-library-page`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/analysis-workbook/brief.md`, "States"; `docs/design/modules/02-analysis/brief.md`, "States"
- `docs/design/mockups/analysis/Main.dc.html`
- `apps/web/src/pages/analyses/` (previous ticket), `apps/web/src/stores/analyses.ts`, `apps/web/src/pages/home/` (how Home draws its section error and Retry; pending row 80)
- `packages/ui/src/components/dropdown-menu/`, `input/`, `empty-state` or the export the skill maps for an empty state, `notice` if it exists

## Requirement

The library's actions and its states, as the brief describes them:

- New folder: pressing it opens a name field in place at the top of the folder list (no modal, no popover) with Create and Cancel; Enter creates, Escape cancels; a blank name keeps the field with the hint "Name is required"; a duplicate shows the service's message under the field; success selects the new folder.
- Move to…: each table row has a row menu (`DropdownMenu`) with one item "Move to…" that opens the list of folders (Unsorted included, the current one marked and disabled) as a submenu or a second level of the same menu; choosing one calls the store; the row leaves the table and both folder counts update; a failure shows the service's message as a notice above the table and keeps the row.
- Empty folder: "This folder has no analyses yet." with a New analysis button leading to `/analyses/new`. A library with no folders shows Unsorted only (already true by construction).
- Error (any non-503 failure or a network error after the first load): the page keeps its head and the folder list it has and shows "Could not load the analyses." with Retry in the list or table area that failed.
- Unavailable (503 `database-unavailable` or no connection on first load): the page keeps its head and shows "The analyses service is not available. Nothing can be changed until it is back." with Retry; New folder, the row menus and the search are absent until Retry succeeds.
- Both notices use the same parts Home uses for its section error (pending row 80's pattern), so the product has one error pattern.

## Acceptance

1. Given the library, when New folder → "Quality" → Enter, then Quality appears in the list with "0 analyses" and is selected, showing the empty text and a New analysis button.
2. Given the row "Weekend discharges" in Unsorted, when Move to… → Quality, then the row disappears, Unsorted reads "1 analysis", Quality "1 analysis", and selecting Quality lists it.
3. Given New folder with a blank name, then the hint "Name is required" shows and nothing is created; with "quality", the message "A folder with this name exists".
4. Given the titration service stopped, when the page reloads, then the head stays, the notice "The analyses service is not available. Nothing can be changed until it is back." shows with Retry, and no New folder button or row menu exists; starting the service and pressing Retry restores the lists.
5. Given the service running, when the page is open and the service is stopped, then the next Move to… keeps the row and shows the service message; the page is not blank.

## Constraints

- No modal for content; the name field is in place; the row menu is the only popover and it holds actions only.
- Texts exactly as written here (they are recorded as the brief's States and pending row 80's pattern).
- `@helios/ui` parts only; vocabulary rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rename and delete folder.
- Drag and drop between folders.
- The analysis page.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: page tests for New folder (success, blank, duplicate), Move to…, empty, error and unavailable renderings with a mocked store.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
