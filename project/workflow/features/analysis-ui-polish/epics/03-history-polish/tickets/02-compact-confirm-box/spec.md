# Ticket 02 · Compact confirmation box: Restore and Deprecate

Feature: `analysis-ui-polish` · Epic: `03-history-polish` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 15)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design": a confirmation is a box in place, never a modal), `packages/ui/README.md`
- `docs/design/mockups/analysis/History-Restore.dc.html` and `Publish-Deprecate.dc.html` (as epic 01 leaves them)
- `packages/ui/src/components/confirm-box/confirm-box.tsx`, `.stories.tsx`, `.test.tsx`; `packages/ui/src/index.ts`
- `apps/web/src/pages/analyses/RestoreBox.tsx`, `VersionDetail.tsx` (`VersionActions`, `VersionHead`), `DeprecateBox.tsx`, `PublishDetail.tsx` (line ~147)
- Tests: `apps/web/src/pages/analyses/HistorySegment.test.tsx` (Restore), `AnalysisDeprecate.test.tsx`
- `.claude/workflow/features/analysis-ui-polish/brief.md`, decisions 2 and 4

## Requirement

`ConfirmBox` draws the box the design decided and both uses sit where it was drawn:

- `ConfirmBox` (`@helios/ui`): at most 520px wide (`max-w-[520px]`, full width below that), padding 16px 18px, raised surface with its border; the title 14px semibold strong; the consequence 13px muted with 19px line height, 14px above the actions; the actions right-aligned inside the box, Cancel then the confirm button; `tone="danger"` colours the border with the destructive token and the confirm button destructive. Focus, Escape, `busy` and `error` behave as today. Story and test updated (`renders at most 520px wide` is not testable in jsdom: test the classes/attributes the design names instead; a fidelity fixture `confirm-box.fixture.tsx` pixel-matches the artboard's box).
- Restore (`VersionDetail.tsx`): while the box is open it renders as the first element of the detail body, under the header, and the header's actions ("Open read-only", "Restore") are not rendered; Cancel brings them back; the box's texts are unchanged (`Restore version X?`, `A new version Y will be saved with its content. Unsaved changes on this page will be lost.`).
- Deprecate (`PublishDetail.tsx` / `DeprecateBox.tsx`): the box stays in the page flow under the Publish line with 28px above it (`mt-7`), danger tone, texts unchanged.
- Tests: `confirm-box.test.tsx` gains `danger tone marks the box and its confirm button`; `HistorySegment.test.tsx` gains `Restore hides the detail actions while the box is open`; `AnalysisDeprecate.test.tsx` keeps passing.

## Acceptance

1. In History, selecting a version and pressing Restore shows a box no wider than 520px at the top of the detail, with its two buttons inside the box's bounds at its right; "Open read-only" and "Restore" are absent while it is open; Cancel closes it and the two buttons return.
2. On Publish, "Deprecate this analysis" shows the box at least 26px below the Publish line, with a red border and a red Deprecate button, no wider than 520px.
3. `pnpm --filter @helios/ui check`, `test` and `build` are green; `pnpm --filter @titration/web check` and `test` are green.

## Constraints

- Never a modal or popover; nothing dims.
- Tokens only; light and dark.
- The texts of both boxes are not changed (they are the honest wording already shipped).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Orchestrator note (2026-11-05, from artboard Publish-Deprecate, decision 2 R2): while the Deprecate box is open the whole Publish form stays rendered and unchanged (version choice, message, the "Publish X" button, its review line and the "Deprecate this analysis" trigger); the box is appended in the flow 28px under it. `PublishDetail.tsx` must stop replacing `PublishForm` with `DeprecateBox`; the Publish button may stay enabled, as the artboard draws it.

## Out of scope

- The delete-block dialog (pending row 96).
- The Working copy row (ticket 01), the count (ticket 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
