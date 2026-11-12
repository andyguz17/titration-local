# Ticket 01 · A keystroke renders the editor only

Feature: `web-responsiveness` · Epic: `03-typing-renders-only-the-editor` · Size: M · Depends on: `02-analysis-page-stays-responsive/01-web-block-list-isolation`

## Read first

- `AGENTS.md` (rules 2, 9, 13, 18)
- `.agents/skills/ui/SKILL.md` (one code editor per page; a component bug is fixed in `packages/ui`)
- `docs/design/modules/02-analysis/brief.md`, line 35 ("One code editor") and Decision log v2, v6
- `docs/design/05-pending.md`, rows 94, 102, 109 (edited code lives in the browser until Save version, no autosave)
- `apps/web/src/stores/analyses.ts` (`setDraftCode` 570-576)
- `apps/web/src/pages/analyses/BlockDetail.tsx` (`BlockCode` 174-194, Show code 240 and 275), `BlockList.tsx` (line 71), `AnalysisFrame.tsx` (line 60)
- `apps/web/src/pages/analyses/AnalysisCode.test.tsx`, `ReadOnlyEditor.test.tsx`
- `packages/ui/src/components/code-editor/code-editor.tsx` and `engines/codemirror.tsx` (484-515)
- GitHub issue #31, the comment "Measurement, 2026-11-09"

## Requirement

Each keystroke in the code editor stores the draft code of the block, and that store change renders the whole block list and the selected block's output (result table, chart or text) again. When the ticket is done, a keystroke renders the code editor and whatever shows the draft itself, nothing else: the block list renders only when a block's edited state changes (the first key of an edit, or an edit undone back to the saved code), and the block's output renders only when the result or the "result is from the last run" state changes. What the person sees is identical: the edited mark, "Save version", the line "The result below is from the last run. Run block to see your change." and the draft kept when switching blocks.

## Acceptance

Each statement is covered by a test in `apps/web/src/pages/analyses/BlockDetail.keystroke.test.tsx` whose title is the quoted text.

1. "keystrokes after the first do not render the block rows": 20 changes of the draft code of one block render `BlockRows` at most once in total.
2. "keystrokes after the first do not render the block output": with a result of 500 rows shown, 20 changes of the draft code render the output at most once in total (the switch to the last-run state).
3. "the draft survives switching blocks": type in block 2, select block 3, select block 2 → the editor shows the typed text.
4. "the first keystroke enables Save version and marks the block as edited".
5. The existing analysis tests pass unchanged in their assertions, including "mounts exactly one editor" in `AnalysisCode.test.tsx`.

## Constraints

- No markup or copy change; no autosave and no network call on a keystroke (pending rows 94, 102, 109).
- If the editor component itself has to change, change it in `packages/ui` with its tests and fidelity check, and say so in the report; do not patch it from the app.
- Another feature (`health-version-and-fixes`) edits `BlockList.tsx`: touch only what the selector needs (AGENTS.md rule 18).
- Tests count renders; none asserts elapsed time. No new dependency.

## Out of scope

- The editor's per-block state cache and the run poll: the measurement on #31 shows neither builds up.
- Editor help and highlighting (#115, #106); serving rows in windows (#116).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
