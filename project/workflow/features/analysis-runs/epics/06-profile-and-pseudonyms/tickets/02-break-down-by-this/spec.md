# Ticket 02 · Break down by this

Feature: `analysis-runs` · Epic: `06-profile-and-pseudonyms` · Size: M · Depends on: `06-profile-and-pseudonyms/01-view-profile`

## Read first

- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" points 4 (a block out of the Document, "Not in document") and 6 (Break down by this adds a Compute block not in the Document)
- `docs/design/mockups/analysis/Workbook-Editor-Data.dc.html`, `Workbook-Editor-State.dc.html` (the out-of-Document row and band)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 11, 12
- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`, `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Analyses/AddBlock/` (the existing command: type, title, code, `inDocument`), `Analyses/Runs/` (`RunBlock`), `Titration.Infrastructure/Analyses/Runtime/` (the binding: `ctx.read`, `output`)
- `apps/web/src/pages/analyses/ViewDetail.tsx` (the button of ticket 01), `BlockDetail.tsx`, `apps/web/src/stores/analyses.ts` (`addBlock`, `startRun`, `selectBlock`)

## Requirement

- Pressing Break down by this on a column: the store adds a compute block through the existing `AddBlock` command with `inDocument: false`, title "By <column>" and the code
  ```python
  rows = ctx.read("<view>")
  by_<column> = rows.groupby("<column>", dropna=False).size().reset_index(name="rows").sort_values("rows", ascending=False)
  output("by_<column>", by_<column>, title="By <column>")
  ```
  then switches the segment to Blocks with the new block selected and starts a Run block for it (the store's `startRun(blockId)`); the row reads "Running · N s" and then its data line; the result is a table with one row per distinct value and the count, sorted descending, with its source line. The row carries "Not in document" and the detail its band, as the workbook built them.
- The view name and column come from the profile's data; the code is generated in the web from a single template function with tests; no server change beyond what exists (if `AddBlock` lacks a field the template needs, add it there with its test).
- A run already in progress: the block is added and selected and the Run block button shows "A run is in progress" instead of starting; the person runs it later.

## Acceptance

1. Given the profile of `v_pending_at_discharge`, when Break down by this on `service_line` is pressed, then the Blocks segment shows a new last block "By service_line", selected, "Not in document", running, and within a minute a table with one row per service line (7) and a `rows` column, sorted descending, with a source line naming the run.
2. Given Break down by this on `test_code`, then the table has one row per distinct test code with counts.
3. Given a run in progress, then the block is added and selected and Run block reads "A run is in progress".
4. Given the Document view, then the new block is not shown.
5. Given the store tests, then the template produces the exact code above for `v_pending_at_discharge` and `service_line`, `addBlock` is called with `inDocument: false`, and `startRun` is called with the new id.

## Constraints

- Only `@helios/ui`; the block is out of the Document (the workbook's rule: added from a view starts out).
- Vocabulary: "Break down by this", "Not in document".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Query this view (exists); the Assistant.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and the service checks if touched); the ui skill greps find nothing.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No protected health information, no secrets.
- Nothing committed; the report lists the files touched.
