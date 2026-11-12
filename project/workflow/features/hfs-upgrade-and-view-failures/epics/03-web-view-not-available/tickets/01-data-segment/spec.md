# Ticket 01 · The Data segment shows a view that is not available

Feature: `hfs-upgrade-and-view-failures` · Epic: `03-web-view-not-available` · Size: M · Depends on: `02-views-survive-a-broken-view/01-list-views-availability`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`: walkthrough point 6, States ("A view not available"), Decision log v14
- Artboards: `docs/design/mockups/analysis/Workbook-Editor-Data-Unavailable.dc.html`, `Workbook-Editor-Data-Unavailable-Selected.dc.html`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade-and-view-failures/brief.md` (decisions 1, 2, 8; Scope › Out)
- `apps/web/src/pages/analyses/ViewRows.tsx`, `DataSegment.tsx`, `ViewDetail.tsx`, `ViewProfile.tsx`, `views.ts` (the strings), `new-analysis.ts` (`viewRowCount`)
- `apps/web/src/stores/analyses.ts` (`loadViews`, lines 517-531), `stores/view-profile.ts`, `services/analyses/index.ts` (`listViews`, `getViewProfile`)
- Tests: `apps/web/src/pages/analyses/AnalysisDataSegment.test.tsx`, `ViewProfile.test.tsx`, `stores/analyses.test.ts`

## Requirement

The Data segment of an analysis shows a view the list returns with `available: false` as the artboards draw it.

In the list:

- The row keeps its place. Its lead shows the warning icon; its title is the view's name, muted; its second line is exactly `Not available right now`, in place of the description and the size.
- Rows of available views do not change.

Selected:

- The detail is the same page with the same sections. Under the head, a band with the text `This view is not available right now. Its rows and figures cannot be shown. The other views are not affected.` (the first sentence strong) and the button `Try again`.
- `Query this view` is disabled.
- The facts line shows the description and what the view is built from; it shows no data-as-of and no row count.
- `Columns` lists the columns the list item carries; when it carries none, the section says `Not shown while the view is not available.`
- `For your parameters` and `Sample rows` each say `Not shown while the view is not available.` The page requests neither the profile nor the sample rows of a view that is not available.
- `Try again` loads the views list again. If the view comes back available, the page shows it as any other view.

The generated client types are regenerated from the titration contract (`available`, nullable `rowCount`); every place that formats a row count handles a view without one.

## Acceptance

1. With one view not available, the Data list shows every view; that row shows the warning icon and `Not available right now`, and no description or size.
2. The state is not conveyed by colour alone: the text and the icon are both present, and the icon has an accessible name or is hidden from assistive technology with the text carrying the state.
3. Selecting it shows the band, `Try again`, a disabled `Query this view`, the columns, and the two "Not shown…" lines; the network shows no profile or sample request for that view.
4. `Try again` re-requests the views list; when the view is available again, the band is gone and the row is a normal row.
5. With every view available, the page is unchanged.
6. When the list itself fails with `hfs_unavailable`, the page shows `Views are not available right now.` with Retry, as today.

## Constraints

- Build only what the two artboards draw, with `@helios/ui` exports (`ListDetailItem`, `ListDetailItemLead`, `ListDetailItemTitle`, `ListDetailItemMeta`, the notice or alert the page already uses for the band, icons from `@helios/ui/icons`). A missing icon or variant is added in `packages/ui` as the ui skill says, never drawn locally.
- New copy lives in `apps/web/src/pages/analyses/views.ts` beside the existing strings.
- Not built (brief, Scope › Out): the `Ask about it` button and the note under the list that the artboards draw; the application has neither today.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New analysis › Start from the data (ticket 02).
- The code editor's suggestions and any other reader of the views list.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; `packages/ui` is rebuilt and its checks are green if it changed.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
