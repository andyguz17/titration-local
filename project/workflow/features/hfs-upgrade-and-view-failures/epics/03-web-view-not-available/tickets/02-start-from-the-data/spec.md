# Ticket 02 · Start from the data: a view that cannot be picked

Feature: `hfs-upgrade-and-view-failures` · Epic: `03-web-view-not-available` · Size: S · Depends on: `03-web-view-not-available/01-data-segment`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`: walkthrough point 2, States ("A view not available"), Decision log v14
- Artboard: `docs/design/mockups/analysis/Create-Data-Unavailable.dc.html`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade-and-view-failures/brief.md` (decision 4)
- `apps/web/src/pages/analyses/DataDetail.tsx` (the rows at 93-113, `chosen` at 40, the label at 64, the note at 69), `new-analysis.ts`, `views.ts`
- Test: `apps/web/src/pages/analyses/NewAnalysisData.test.tsx`

## Requirement

In New analysis › Start from the data, a view the list returns with `available: false`:

- is listed in its place, with the warning icon in the row's lead and the second line exactly `Not available right now`, in place of the description and the size;
- cannot be picked, by pointer or by keyboard; the row is disabled;
- is counted in the total of the label: `Data · {chosen} of {all listed} views chosen`;
- is removed from the chosen views if it was picked and a later load of the list returns it as not available.

When at least one listed view is not available, the note under the list ends with the sentence `A view that is not available right now cannot be picked.` after the existing `Pick more than one and block 1 joins them on the encounter.`; with every view available the note is as today.

Create analysis never sends a view that is not available.

## Acceptance

1. With one view not available, the picker lists every view; that row shows the warning icon and `Not available right now`, is disabled, and clicking it or pressing Enter or Space on it picks nothing.
2. The label counts it in the total and never in the chosen.
3. The note carries the extra sentence only while a listed view is not available.
4. A view picked earlier that comes back not available is no longer chosen, and the label says so.
5. With every view available, the page is unchanged.

## Constraints

- Build only what the artboard draws, with `@helios/ui` exports (`ListDetailItem` with the `pick` variant, `ListDetailItemLead`, icons from `@helios/ui/icons`); reuse what ticket 01 added for the row. A missing variant is added in `packages/ui` as the ui skill says.
- Reuse the strings of `apps/web/src/pages/analyses/views.ts`; the one new sentence lives beside the existing note text.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Data segment (ticket 01).
- Server-side validation of the chosen views (unchanged).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
