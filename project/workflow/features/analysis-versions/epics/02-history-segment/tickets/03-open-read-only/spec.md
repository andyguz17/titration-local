# Ticket 03 · Open a version read-only

Feature: `analysis-versions` · Epic: `02-history-segment` · Size: M · Depends on: `02-history-segment/02-history-list-and-detail`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` ("Scope": Open read-only; "Planning notes": the Editor in a read-only state)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md` ("same page in every state", task views)
- `apps/web/src/pages/analyses/AnalysisPage.tsx`, `AnalysisFrame.tsx`, `BlockList.tsx`, `BlockDetail.tsx`, `AnalysisHead.tsx`, `AnalysisDefaultPage.tsx` (its existing `readOnly` flag)
- `packages/ui/src/components/list-detail/list-detail.tsx` (`ListDetailBand`), `code-editor/`

## Requirement

Open read-only in History navigates to `/analyses/:id/editor?version={number}`. The Editor renders the blocks of `GET /versions/{number}` instead of the analysis's current blocks, in a read-only state:

- A band at the top of the Editor (under the views line): "Viewing version {number} · read-only" with the link "Back to History" (to `/history/{number}`) and, when the version is not the latest, the text "The current version is {latest}."
- The head keeps the badge, Ask and the title; Save version, Publish and Run are absent. The views line is present; Editor is selected; Document, Runs and History work as usual (they leave the read-only state).
- Block list and detail as in the Editor, with the version's titles, order and Document flags; the code editor is read-only (no typing, no "Unsaved changes"); Run block, Add block, Delete block, Move, Add to document, Approve and Request changes are absent; block results show the stored results of the latest run of that version when the API gives them, otherwise the result area says "Not run in this version." The parameters on the views line are read-only text.
- Leaving the read-only state (Back to History, another view, or removing the query) restores the normal Editor with the store's draft code untouched.
- A `version` that does not exist answers the segment's error state "Version {number} was not found." with the Back to History link.

## Acceptance

1. Given History with 0.1 selected, when Open read-only is pressed, then the URL is `/analyses/{id}/editor?version=0.1`, the band reads "Viewing version 0.1 · read-only" and "The current version is 0.2.", and the head has no Save version, Publish or Run.
2. In that state block 1 shows the code of 0.1 (without `-- grouped by week`), typing in the editor changes nothing, and no block action buttons exist.
3. When Back to History is clicked, History opens with 0.1 selected; the normal Editor afterwards shows the current code and any draft code that existed before.
4. `/editor?version=9.9` shows "Version 9.9 was not found." with the Back to History link.
5. Given the latest version, the band has no "The current version is" text.

## Constraints

- One Editor page in two states; no new route or page component for the read-only view.
- No raw HTML, tokens only, `@helios/ui` components.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Restore (ticket 05), the deprecated read-only state (epic 04, which reuses this state's pieces).

## Definition of done

- Tests for the band, the absent actions, the read-only editor, the Back link and the unknown version pass; the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
