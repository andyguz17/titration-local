# Ticket 02 · Format wired in Analysis, Transforms and CDS Hooks

Feature: `code-editor-assist` · Epic: `04-format-in-the-editor` · Size: M · Depends on: `04-format-in-the-editor/01-format-action-component`, `02-code-service-format/02-format-endpoint`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/design/modules/02-analysis/brief.md`, walkthrough point 5 "Code", "Patterns fixed here for every module" and the Decision log row of this feature
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `apps/web/src/pages/analyses/BlockDetail.tsx` (`BlockCode`), `apps/web/src/pages/transforms/TransformCode.tsx`, `apps/web/src/pages/cds-hooks/NewHook.tsx`, `HookPage.tsx` (read-only)
- the `formatCode` service function of ticket `03-assistant-deliveries-formatted/01-page-tool-formats` (create it here with the same contract if that ticket has not landed)
- `apps/web/src/pages/analyses/AnalysisCode.test.tsx`, `AnalysisBlocks.test.tsx`
- `apps/web/README.md`

## Requirement

Mount `CodeEditorFormat` after Copy in the three places a person edits code: the block code of an analysis (SQL, Python and chart JSON blocks; not Commentary, whose language the service does not format), the Transforms workbench draft and New hook in CDS Hooks. Each passes a `format` that calls the web's `formatCode(language, code)` and maps the service's answers: 200 to the code, `syntax_error` to the syntax failure with its line and message, anything else to unavailable. In an analysis the formatted code goes through the same draft path as typing, so the block shows "Edited by you · not run yet" and the head shows "Unsaved changes" only when the text changed. Read-only editors (a person without `blocks.editCode`, a saved transform version, `HookPage`) show no Format.

## Acceptance

1. In an analysis, Format on hand-typed one-line SQL lays it out, marks the block edited and offers Run block; Format again changes nothing and marks nothing.
2. Shift+Alt+F does the same with focus in the editor.
3. Format on a chart spec missing its closing brace leaves the code as is and shows "Not formatted · syntax error on line N".
4. A Commentary block's code shows Copy and no Format.
5. The Transforms workbench draft and New hook show Format and it lays out Python; the hook page (read-only) shows no Format.
6. With the titration service unreachable for the call, the bar shows "Could not format · try again".

## Constraints

- The app composes library parts; no restyling in the app (ui skill).
- One `formatCode` in `apps/web`, shared with the page tool.
- Vocabulary (AGENTS.md rule 9): the Assistant, a Conversation, Save version, transform, Organization; never "chat", "commit", "mapping", "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Format in `apps/mvp` (the demo has its own editor).
- Explore pages (stubs today).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; when `apps/web` is touched, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` too.
- Light and dark, keyboard reachable, focus ring from tokens; no hex, tokens only.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
