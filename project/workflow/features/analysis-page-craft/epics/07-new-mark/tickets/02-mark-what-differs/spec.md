# Ticket 02 · The page marks every block that differs from the previous version

Feature: `analysis-page-craft` · Epic: `07-new-mark` · Size: M · Depends on: `07-new-mark/01-block-fingerprints`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/ui/SKILL.md`, artboards `Artifact-New-Arrives`, `Artifact-New-Hover`, `Artifact-New-Any`, `Artifact-New-Below` in `docs/design/mockups/conversation-first/project/`
- `packages/ui/src/page/new-mark.tsx` (`useAddedMark`, `AddedMark`, `NewBar`), `new-below`, their tests; `packages/ui/src/page/page.tsx` (`Part`)
- `apps/web/src/pages/conversation/AnalysisPageFrame.tsx`, `ShownPageFrame.tsx`, `AnalysisVersionView.tsx`, `apps/web/src/artifact-frame/frame/` (where the page is compiled), `stores/component-seen.ts`, `stores/page-analysis.ts`
- `docs/design/05-pending.md` rows 280, 281 and 284

## Requirement

The frame marks every block the version's `differs` list names, by wrapping each block when the page is compiled, so a block of the page's own markup is marked exactly like a kit part and nothing depends on an `id` or on `Part`. The mark is the drawn one (the orb, the dots, Seen, "N more new components below"). On hover it shows the sentence of what the version changed. The gaps of pending row 281 are closed: a Seen that could not be kept leaves the mark and says so by the existing error line; blocks above the view are counted like those below.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After a request that adds a hand-drawn block (an `svg` with no `id`), that block shows the mark when it comes into view.
2. After a request that changes the text of an existing block, that block shows the mark; an untouched block does not.
3. Pressing Seen removes the mark and it stays removed after a reload.
4. With an earlier version open, the marks are those of that version.
5. With reduced motion nothing moves and the mark still shows.
6. Version 1 of an analysis shows no mark.

## Constraints

- The mark's look and copy are the artboards'; only the hover sentence differs (pending row 284).
- `Part` stays as a way to name markup; it no longer decides the mark.
- The check's renderer shows no marks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A mark for removed blocks.
- Changing the list of versions.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
