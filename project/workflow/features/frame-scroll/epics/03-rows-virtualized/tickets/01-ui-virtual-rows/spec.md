# Ticket 01 · Table renders only the rows in view

Feature: `frame-scroll` · Epic: `03-rows-virtualized` · Size: L · Depends on: `02-frame-scroll/01-ui-list-detail-scroll`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 15)
- `.agents/skills/ui/SKILL.md` (tokens; "never changed in `packages/ui` just to satisfy an app check"; fidelity; stories tagged `inferred`)
- `packages/ui/README.md`
- `packages/ui/src/components/table/table.tsx` as left by ticket 02/01 (scroll mode, sticky `TableHeader`, `TableWrap` = `data-slot="table-container"`, `TableBody`, `TableRow`, `TableCell`, `TableFoot`), its `.test.tsx`, `.stories.tsx`, `.fixture.tsx`
- `packages/ui/src/components/block/block.tsx` (`BlockTable`, cell padding, `BlockOutput`)
- `docs/design/mockups/design-system/components/DataTable/README.md` (the dense table, always inside a scroll container)
- `docs/design/modules/02-analysis/brief.md`, Decision log row `2026-11-05 | v5` (epic 01)
- `.claude/workflow/features/frame-scroll/brief.md` (decision 1)

## Requirement

`Table` gains a virtualized body: a consumer hands it the rows and a row renderer, and only the rows inside the scrolling container plus an overscan margin exist in the DOM; the table keeps its full height so the scrollbar reflects every row, the sticky header stays, and the look of each row is identical to the plain table (same cells, padding, borders, tabular figures).

- **API.** A `TableVirtualBody` (name free, exported with the other `Table*` parts) that takes `rows: readonly T[]`, `rowKey`, `renderRow(row, index)` (or `renderCells`), the scrolling element (the `TableWrap` in scroll mode, obtained through a ref the consumer passes or that `Table` provides) and an estimated row height taken from the dense table's row height. `BlockTable` can use it the same way.
- **Library.** `@tanstack/react-virtual` (latest stable), added to `packages/ui` dependencies; stated in the report and in the pull request. No other dependency.
- **Layout.** Virtual rows are absolutely positioned or spaced with a top and bottom spacer row so that columns keep their widths (the header's columns and the body's columns stay aligned: measure with the approach that keeps `<table>` semantics; a `<tr>` spacer with a single full-span `<td>` of the remaining height is acceptable). The total height equals rows × measured row height. Dynamic row heights are measured (`measureElement`) so a wrapped cell does not misalign the rest.
- **Before layout and in jsdom.** When the scroll element has no measured size yet (first paint, jsdom tests), the body renders the first rows up to an initial viewport estimate (`initialRect`, for example 600 px), never zero rows, so a small table shows every row immediately and existing app tests that count rows keep passing.
- **Small tables.** With fewer rows than fit in the container nothing is virtualized away: all rows exist, no spacer height below them, no empty space.
- **Sticky header** from ticket 02/01 keeps working above the virtual rows (the `thead` stays in the same `<table>`).
- **Keyboard.** Scrolling with keys inside the container works as with any scroll region. Row selection (pending rows 130–132) is out of scope.
- **Tests.** With 10,000 rows in a 600 px container: fewer than 80 `tr` elements in the body; after setting `scrollTop` to the end, the last row's key is rendered and the first is not; with 5 rows, exactly 5 `tr` elements and no spacer height; header sticky; default (non-virtual) `TableBody` unchanged.
- **Story.** A `Table` story with 5,000 rows in scroll mode, tagged `inferred`. Fidelity for existing screens unchanged.

A dated line in `packages/ui/README.md`.

## Acceptance

1. Given a virtual table with 10,000 rows inside a 600 px scroll container, when rendered, then the body holds fewer than 80 row elements and the container's `scrollHeight` is at least 10,000 × the row height × 0.9.
2. Given that table, when the container is scrolled to its end, then the last row is rendered and the first is not; when scrolled back to 0, the first row is rendered again.
3. Given a virtual table with 5 rows, when rendered, then exactly 5 row elements exist and the table is not taller than those rows plus the header.
4. Given a virtual table rendered where the container has no size (jsdom), when rendered, then at least the first rows are present (never an empty body for a non-empty list).
5. Given the existing stories and fidelity screens, when `fidelity -- --all` runs, then nothing changed (known exceptions `home/Home-Dark` and `transforms/Main`).
6. `pnpm --filter @helios/ui check`, `test`, `build` are green; `@tanstack/react-virtual` is the only new dependency and `pnpm-lock.yaml` is updated.

## Constraints

- Tokens, never hex. No new look: a virtual row is pixel-identical to a plain row.
- The plain `TableBody` keeps working for every current consumer (lists on Sources, Transforms, Runs…): this ticket adds, it does not replace.
- Do not touch `apps/web` (ticket 02 switches `RowsTable`).
- `pnpm install` after adding the dependency updates the lockfile; `--frozen-lockfile` must pass afterwards.
- Follow the existing structure of the workspace; state the new dependency in the report.

## Out of scope

- Switching the app's tables (ticket 02).
- Windowed fetching from the service (#116).
- Row or cell selection.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @helios/ui build` and `pnpm --filter @helios/ui fidelity -- --all` are green (known exceptions above).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and names the dependency added.
