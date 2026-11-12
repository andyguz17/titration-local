# Ticket 02 · History list and detail

Feature: `analysis-versions` · Epic: `02-history-segment` · Size: M · Depends on: `01-versions-in-the-service/02-list-and-get-with-diff`, `02-history-segment/01-save-version-in-the-head`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` ("Scope", "Behaviour", "States", S1 and S2)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, point 13 and "Patterns fixed here for every module" 2
- `docs/design/mockups/analysis/History.dc.html` (layout and copy; the Working copy row loses "Autosaved", the facts replace the sentences, the diff control sits on every changed row, pending row 108)
- `apps/web/src/pages/analyses/RunsSegment.tsx`, `RunList.tsx`, `RunDetail.tsx` (the segment pattern to mirror), `AnalysisViewsLine.tsx`, `routes.tsx`
- `apps/web/src/pages/transforms/TransformVersions.tsx` (`CodeDiff` usage)
- `packages/ui/src/components/diff/code-diff.tsx`, `list-detail/`, `item/list-row.tsx`

## Requirement

Route `/analyses/:id/history/:number?`; the views line gains `History N` (N = number of versions) after Runs; `AnalysisView` gains `"history"`. List and detail (`ListDetail*`), list 320px with a search box over number and message (every left list has a search).

List, newest first:

- First row "Working copy": title "Unsaved changes" with the line "N blocks changed" when the store has edits (N = blocks whose draft code differs); otherwise title "No unsaved changes" with the line "Same as {latest}". Selecting it shows a detail with that same text and a Save version button that opens ticket 01's box. Absent when there is no version (see empty state).
- One row per version: `{number}` plus ` · Published` when published, the message as the title, the line `{savedBy} · {when} · ran N times` (the runs part only when N > 0; "just now" under a minute, otherwise the day the way Runs names runs). A restored version's line starts "Restored from {restoredFrom} · ".
- Footnote under the list: "A version is saved when you press Save version. Runs always point to one."
- Empty state (no versions): "No version saved yet. Press Save version to create 0.1." with a Save version button that opens ticket 01's box.

Detail of the selected version (`GET /versions/{number}`):

- Head: label `{number}` (plus the Published badge when published), the message as the title, buttons Open read-only (ticket 03) and Restore (ticket 05; render disabled with the hint "Arrives with restore" until then).
- Meta line: "Saved by {savedBy} · {savedAt} · compared with {previous}" (or "· first version") and "· run N times" when N > 0.
- Section "What changed" with the counts "A added · C changed · R removed · U unchanged" (omit zero parts except unchanged).
- When `summary.status` is `pending`: a quiet status line under the label, `role="status"`, "Writing a summary of the changes…" with the busy indicator; the page refetches the version every 3 seconds while the selected version is pending and stops when it is `ready` or `skipped`.
- One row per block that is not unchanged, in the API's order: the block type as the small label, the title, the mark Added / Changed / Removed (ok, warn, danger pairs), then: when the block's `summary` is a string, the summary as the main line and `factLine` in the small mono line below; otherwise `factLine` as the main line. Under every row a collapsed control "Show the code that changed" ("Show the text that changed" for commentary) that expands in place to `CodeDiff` with the `diff` entries, header "{title}, {previous} to {number}", with Copy. Red and green appear only inside that expanded diff.
- When every block is unchanged (a published copy or a restore of the latest): "Same as {previous}." and no rows.
- Footer: "Restore makes a new version from this one. Nothing is lost, and runs that point to other versions are not affected."

Loading: skeletons in place. Error: the segment keeps its frame and says "History could not be loaded. {message}" with Retry. Deprecated analysis: the segment is readable (epic 04 removes Restore).

## Acceptance

1. Given two versions, when History opens, then the views line reads History 2, the list has the Working copy row then 0.2 then 0.1, and 0.2 is selected by default (newest) with the URL `/history/0.2`.
2. Given 0.2 changed block b1 by one added line, the detail reads "What changed · 1 changed · N unchanged", has one row for b1 with "Changed", the main line "Code changed · +1 −0 lines", and a collapsed "Show the code that changed"; expanding it shows one green line "-- grouped by week"; no diff colours elsewhere.
3. Given a version whose `summary.status` is `pending`, the status line "Writing a summary of the changes…" shows; when the service answers `ready` with a sentence for b1, within 5 seconds the row's main line is that sentence and "Code changed · +1 −0 lines" sits below it in small text; when the service answers `skipped`, the status line disappears and the fact line stays.
4. The Working copy row reads "No unsaved changes · Same as 0.2"; after an edit in the Editor it reads "Unsaved changes · 1 block changed" and selecting it offers Save version.
5. Given an analysis without versions, History shows the empty state with a working Save version button.
6. Typing `week` in the list search narrows the rows to the versions whose message contains it and reads "1 of 2 match".

## Constraints

- `CodeDiff`, `ListDetail*`, `ListRow*`, `Segmented*` from `@helios/ui`; no new diff component.
- No red or green outside the expanded diff (brief pattern 2).
- The polling interval is 3 seconds and runs only while the selected version is `pending` and the segment is mounted.
- Copy as written above; "Conversation" never "chat"; "Save version" never "commit".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Open read-only (ticket 03) and Restore (ticket 05) beyond their placeholders.
- The Assistant call itself (epic 05): this ticket renders whatever the API returns.

## Definition of done

- Tests for the list, the default selection, the detail rows, the diff control, the summary states with the polling, the Working copy row, the empty state and the search pass; the tests that asserted "no History" are updated.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
