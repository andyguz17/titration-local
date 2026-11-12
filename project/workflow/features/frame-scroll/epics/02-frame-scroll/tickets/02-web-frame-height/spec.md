# Ticket 02 · The Shell gives the height; pages scroll inside their regions

Feature: `frame-scroll` · Epic: `02-frame-scroll` · Size: M · Depends on: `02-frame-scroll/01-ui-list-detail-scroll`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 15)
- `.agents/skills/ui/SKILL.md` (a page is library parts plus store reads; no custom CSS beyond layout utilities; the hand-rolled markup grep)
- `apps/web/README.md` (layers, the Assistant dock section, dated lines)
- `docs/design/modules/00-shell/brief.md`, Decision log row `2026-11-05 | v16`; `docs/design/modules/02-analysis/brief.md`, Decision log row `2026-11-05 | v5` (epic 01)
- `apps/web/src/shell/Shell.tsx` (`SidebarProvider` > `AppSidebar` + `SidebarInset` [`AppTopbar`, `NoticeBar`, `<div className="flex-1 p-6"><Outlet/></div>`] + `AssistantDock` + `SelectionBar` + `Palette`)
- `apps/web/src/shell/AssistantDock.tsx` (`sticky top-0 h-svh flex-none`: already its own scroll)
- `apps/web/src/pages/analyses/AnalysisScaffold.tsx`, `AnalysisHead.tsx`, `AnalysisViewsLine.tsx`, `AnalysisParameters.tsx`, `AnalysisFrame.tsx`, `BlockList.tsx` (`scrollIntoView({block:"nearest"})`), `BlockDetail.tsx` (`ListDetailHeader`, `BlockCode`, `BlockFailureNotice`, `BlockContent`, `BlockNav`), `BlockOutputView.tsx` (`RowsTable`, `TableOutput` with `TableFoot`), `AnalysisDocument.tsx`, `RunsSegment.tsx`, `HistorySegment.tsx`, `AnalysisPublishPage.tsx`
- Every other `ListDetail` page: `AnalysesLanding.tsx`, `NewAnalysis.tsx`, `pages/sources/SourcesLanding.tsx`, `NewSource.tsx`, `pages/transforms/TransformsLanding.tsx` (`scrollIntoView({block:"center"})`), `NewTransform.tsx`; the detail components that render `ListDetailHeader` (`FolderDetail`, `PublishDetail`, `RunDetail`, `VersionDetail`, `ViewDetail`, `SourceOverview`, `TransformCode`)
- `packages/ui/src/components/list-detail/list-detail.tsx` as left by ticket 01 (`ListDetailBody`, slots) and `packages/ui/src/components/table/table.tsx` (scroll mode)

## Requirement

The frame gives the height and every page scrolls inside its own region; nothing changes look.

**Shell.** The sidebar wrapper takes exactly the viewport height; `SidebarInset` is a flex column that never overflows it; the topbar and the notice bar never shrink or scroll; the routed page container is the column's remaining height and is the scroll region of a plain page (Home, Settings, anything that is not list-and-detail): it scrolls as a whole, with the topbar fixed. The dock keeps `sticky top-0 h-svh` and its own body scroll. The selection bar and the palette are unaffected.

**List-and-detail pages.** Every page that renders `ListDetail` gives it the container's height (the page root is a flex column with `min-h-0 flex-1`, or equivalent, so `ListDetail` fills it) and wraps the scrolling part of its detail in `ListDetailBody`, keeping `ListDetailHeader` at the top and `ListDetailNav` at the foot: Analyses, New analysis, Sources, New source, Transforms, New transform, Publish, Runs, History, and the Editor. The list column scrolls on its own; `BlockList`'s `scrollIntoView({block:"nearest"})` and Transforms' `scrollIntoView({block:"center"})` keep working inside the list region and never move the page.

**Inside an analysis.** `AnalysisScaffold` is a flex column: head, deprecated band, Save version box, views line (with the parameters) and the library notice never shrink; the view below takes the rest in all four views. Document: the reading column (with its index) is the scroll region. Runs and History: `ListDetail` as above.

**Block detail (decision 4).** In `BlockDetail`, outside `ListDetailBody` and therefore fixed: `ListDetailHeader` (name, `2 · Query · Unsaved changes`, the commands), `BlockCode` when shown (it keeps its own height and its own scroll) and `BlockFailureNotice`; `BlockNav` at the foot. Inside `ListDetailBody`: the output. For a table output the table container is in scroll mode and fills the body (`min-h-0 flex-1`), its column headers stick, and the `TableFoot` data line (`80 rows`) sits under the container, always visible; for other outputs (charts, text, several outputs behind a segmented control) the body scrolls as a whole. Horizontal overflow of a wide table stays inside the table container.

**Tests.** `apps/web` tests: the Shell renders the page container as the scroll region with the topbar outside it; `BlockDetail` renders the header, the code and the notice outside `ListDetailBody` and the output inside; `AnalysisScaffold` keeps head and views line outside the scrolling view. The existing `AnalysisBlocks.test.tsx` expectations (the `80 rows` style data line, `showing the first N` for a truncated compute table) still pass.

A dated line in `apps/web/README.md` under the Shell or layout description: the frame owns the scroll; what is fixed and what scrolls.

## Acceptance

1. Given the Editor with a query block whose result has 80 rows, when the table container is scrolled to its end, then the window itself has nothing to scroll (`document.scrollingElement.scrollHeight === clientHeight`), the page head, the views line, the parameters, the block list, the block head with `Run block`, the data line `80 rows` and previous/next are all inside the viewport, and the table's `thead` is `position: sticky` and still inside the viewport.
2. Given the same block with `Show code` open, when the rows are scrolled to the end, then the code editor's position on screen does not change.
3. Given the window 1440 × 500, when the Editor is shown, then the block list region (`[data-slot="list-detail-list"]`) has `overflow-y: auto` and its bottom edge is inside the viewport.
4. Given the Document, Runs and History views of the same analysis, when each is opened and its scroll region scrolled to the end, then the page head and the views line keep their position and the window has nothing to scroll.
5. Given `/data/sources` with a source selected, when the page is shown, then the window has nothing to scroll, the page head is at the top, `[data-slot="list-detail-list"]` and `[data-slot="list-detail-body"]` both have `overflow-y: auto`.
6. Given the dock open with a Conversation, when its body is scrolled, then `window.scrollY` stays 0 (it already does; this must not regress).
7. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.

## Constraints

- Only layout utilities in `apps/web`; no custom CSS, no hex, no hand-rolled interactive element. A missing part is fixed in `packages/ui` (state it in the report; ticket 01 should have left everything needed).
- Nothing changes look at 1440 × 900 with content that fits: same spacing, same borders. The hand-rolled markup grep of the ui skill stays clean.
- Vocabulary of rule 9 in any copy touched (none is expected to change).
- Do not add row virtualization (epic 03) or touch the dock's follow (epic 04).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The dock's follow of new text (epic 04).
- Row virtualization and the data line copy (epic 03).
- Pages with no `ListDetail` other than making them scroll inside the page container (Home keeps its sticky margin, which relies on the page container being the scroll region: check it still sticks).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
