# Ticket 01 · ListDetail owns the vertical scroll; Table header sticks

Feature: `frame-scroll` · Epic: `02-frame-scroll` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 15)
- `.agents/skills/ui/SKILL.md` ("a gap in a component is fixed in `packages/ui`, never restyled in the app"; tokens, never hex; fidelity)
- `packages/ui/README.md`
- `packages/ui/src/components/list-detail/list-detail.tsx` (the grid with `items-start`, `ListDetailList`, `ListDetailContent`, `ListDetailHeader`, `ListDetailNav`), its `.test.tsx`, `.stories.tsx`, `.fixture.tsx`
- `packages/ui/src/components/table/table.tsx` (`TableWrap` is `w-full overflow-x-auto`; `TableHeader` is a plain `thead`; `TableFoot`), its `.test.tsx` and fixture
- `packages/ui/src/components/sidebar/sidebar.tsx` (the wrapper is `min-h-svh`; `SidebarInset` is a `main` flex column)
- `docs/design/modules/00-shell/brief.md`, Decision log row `2026-11-05 | v16` (epic 01)
- `.claude/workflow/features/frame-scroll/brief.md`

## Requirement

Two library changes so that every list-and-detail page and every long table can scroll inside their own region, with no change to how they look.

**`ListDetail` owns the vertical scroll.** When its parent gives it a height (a flex column with `min-h-0`, or an explicit height), `ListDetail` fills that height instead of growing with its content. Inside it:

- `ListDetailList` (`data-slot="list-detail-list"`) scrolls on its own when the list is taller than the space; its search box and segmented control stay with the list, at its top, as the design draws them.
- `ListDetailContent` (`data-slot="list-detail-content"`) is a column that never overflows its height. `ListDetailHeader` stays at the top and `ListDetailNav` (previous/next) at the foot; both never scroll.
- A new slot `ListDetailBody` (`data-slot="list-detail-body"`, exported like the other `ListDetail*` parts) is the scrolling region of the content: `min-h-0 flex-1 overflow-y-auto`, no border, no padding of its own (the content column keeps its left border and padding). Children of the content outside `ListDetailBody` (header, nav, and anything a page wants fixed such as a block's code editor) stay in place.
- When the parent gives no height (today's stories, tests and any page not yet converted), nothing changes visibly: the grid grows with its content as it does today and `ListDetailBody` has nothing to scroll, so this ticket breaks no consumer before ticket 02 converts the Shell and wraps every page's content in `ListDetailBody`.

**`Table` can be the scroll region.** `TableWrap` (or the `Table` container through `containerProps`) accepts a scroll mode in which the wrap is the vertical scroll container too (`overflow: auto`, height from its parent) and `TableHeader` sticks to its top with the table surface background, so rows never show through it. The default stays as today (`overflow-x-auto` only), and horizontal overflow keeps working in both modes. `TableFoot` is not inside the scrolling region's rows: a consumer can place it under the scrolling wrap so the data line stays visible (ticket 02 does that for block outputs).

**Sidebar wrapper.** The provider wrapper can be told to take exactly the viewport height (`h-svh` instead of `min-h-svh`) so the Shell can hand the height down; default unchanged until the Shell opts in, or the change is harmless to the stories because `SidebarInset` keeps `min-h-0` and scrolls. Pick the smaller change that keeps every story and fidelity screen pixel-identical.

Stories: one `ListDetail` story with a constrained height, a long list and a long content with a header and a nav, tagged `inferred`; one `Table` story in scroll mode with 60 rows, tagged `inferred`. Tests cover the structure (the list region and `ListDetailBody` each own `overflow-y`, the header and nav do not; `ListDetailBody` is exported; the sticky header class in scroll mode; the default mode unchanged). Fidelity for the existing screens unchanged.

A dated line in `packages/ui/README.md` in its convention.

## Acceptance

1. Given a `ListDetail` inside a parent of fixed height with a list taller than that height, when rendered, then the list region (`ListDetailList`) is the element that scrolls (`overflow-y: auto`) and the grid itself is not taller than its parent.
2. Given a `ListDetailContent` with `ListDetailHeader`, a `ListDetailBody` holding long content and `ListDetailNav`, when rendered inside that same constrained parent, then `[data-slot="list-detail-body"]` is the element with `overflow-y: auto`, the header and the nav are outside it, and the content column is not taller than its parent.
3. Given a `ListDetail` with no height constraint, when rendered, then its layout classes and DOM are the same as before this ticket (existing tests and fidelity screens pass unchanged).
4. Given a `Table` in scroll mode, when rendered, then its wrap scrolls in both axes and its `thead` has `position: sticky; top: 0` with an opaque surface background; given the default mode, the wrap only has horizontal overflow and the `thead` is not sticky.
5. `pnpm --filter @helios/ui check`, `test`, `build` and `fidelity -- --all` are green (fidelity failures limited to the known `home/Home-Dark` and `transforms/Main`).

## Constraints

- Tokens, never hex; no new colours: the sticky header uses the table surface token the header already draws on.
- No change to the geometry of any existing artboard: the fidelity screens stay pixel-identical. The only visible difference is which element scrolls.
- No new dependency in this ticket.
- Do not touch `apps/web`: ticket 02 converts the Shell and the pages.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Shell, the analysis scaffold, the block detail (ticket 02).
- Row virtualization (epic 03).
- The dock (epic 04); `AssistantBody` already scrolls on its own.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @helios/ui build` and `pnpm --filter @helios/ui fidelity -- --all` are green (known exceptions above).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
