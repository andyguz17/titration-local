# Ticket 03 · The History count never lies

Feature: `analysis-ui-polish` · Epic: `03-history-polish` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 13, 15)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md` (layers, stores)
- `docs/design/modules/02-analysis/brief.md` point 3 (the views line: "Runs 7 / History 6")
- `apps/web/src/pages/analyses/AnalysisViewsLine.tsx` (`useRunCount`: the Runs pattern to mirror; the History count at line ~49), `apps/web/src/stores/analyses.ts` (`versions`, `loadVersions`, `saveVersion`, `restoreVersion`, `deprecateAnalysis`), `HistorySegment.tsx` (the only caller of `loadVersions` today), `SaveVersionBox.tsx`, `apps/web/src/services/analyses/index.ts` (`listVersions`, `saveVersion`)
- Tests: `apps/web/src/stores/analyses.test.ts`, `SaveVersion.test.tsx`, `HistorySegment.test.tsx`, any `AnalysisViewsLine` test
- `.claude/workflow/features/analysis-ui-polish/brief.md`, decision 3

## Requirement

The History count in the views line is read on arrival and reacts to the actions that change it, without anything else re-rendering or reloading (use case: *save a version* in the versions brief):

- On any view of an analysis, when the versions of that analysis have not been read in this tab, the views line reads them once (the same way `useRunCount` does for Runs) and shows "History N"; with zero versions it shows "History" with no number, as Runs does with zero runs.
- After a successful `saveVersion`, the store's `versions` for that analysis holds the new version (reloaded from the service or appended from the response) so the count becomes N+1 at once; after `restoreVersion` the same; after `deprecateAnalysis` the list is refreshed so the row states follow. A failed save leaves the count as it was.
- No page reload, no navigation, no scroll reset, no change to the open block or the draft texts of other blocks: only the store's `versions` section changes.
- `HistorySegment` keeps working when it is the one that reads the list first (no double read when the views line already did).
- Tests: `analyses.test.ts` gains `saveVersion refreshes the versions so the count follows` and `a failed saveVersion leaves the versions as they were`; a views-line test gains `History shows its count on arrival without opening History`.

## Acceptance

1. Opening `/analyses/<id>/editor` straight from the library shows "History N" in the views line, N being the number of version rows History lists.
2. Saving a version from the Editor (with a message) changes "History N" to "History N+1" without the page reloading: a value set on `window` before the save is still there after it, the URL does not change, the selected block stays selected.
3. With no versions the segment reads "History" with no number.
4. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.

## Constraints

- One read on arrival, cached per analysis in the store (`forId`), as Runs does; never polling.
- The service contract does not change.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Runs count (unchanged), the History list's look (tickets 01 and 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
