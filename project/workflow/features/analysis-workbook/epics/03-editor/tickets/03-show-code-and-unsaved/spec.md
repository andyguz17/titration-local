# Ticket 03 · Show code, the one editor and Unsaved changes

Feature: `analysis-workbook` · Epic: `03-editor` · Size: M · Depends on: `03-editor/02-blocks-and-outputs`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md` (one code editor per page)
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 5, "Patterns fixed here" 3; `docs/design/05-pending.md` row 84
- `docs/design/mockups/analysis/Workbook-Editor-Code.dc.html` (SQL open above the result), `Workbook-Editor-Python.dc.html`, `Workbook-Manual.dc.html`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, Decisions 4, 5, 6; the temporary canvas's "Unsaved changes" artboard is described in pending row 84
- `apps/web/src/pages/analyses/`, `apps/web/src/stores/analyses.ts`
- `packages/ui/src/components/code-editor/` (`CodeEditor*` from `@helios/ui/code`, the lazy CodeMirror engine from `@helios/ui/code/codemirror`, `CodeBlock`), `docs/decisions/0012-helios-ui.md`

## Requirement

The code of the selected block in the one editor of the page, and the "Unsaved changes" state of Decision 4:

- Show code: a toggle in the detail, collapsed by default (the artboards' "Show code" / "Hide code"); open, it mounts `CodeEditor` above the result with the block's language (markdown, sql, python, json), the drawn toolbar (language, what it reads and writes when known, Copy, numbered lines), loading CodeMirror lazily through the engine adapter so the page bundle stays small. Exactly one editor instance exists on the page at a time; selecting another block with the code open shows that block's code in the same editor.
- Editing writes the text to the store's `draftCode[blockId]`; the editor shows `draftCode` when present, else the block's `code`. Nothing is sent to the service.
- Marks while `draftCode[blockId]` differs from `code`: the row's meta line reads "Unsaved changes" in the warn colour (replacing the summary); the detail flag reads "Unsaved changes"; the head shows "Unsaved changes" in the slot next to the disabled Save version. When the text is edited back to equal `code`, the marks go away and the entry leaves `draftCode`.
- Moving inside the analysis (another block, the Data segment, the Document view and back) keeps the edits; opening another analysis clears them (ticket 01's rule); a page reload loses them: the page registers the browser's `beforeunload` prompt while `hasUnsavedChanges()` is true and removes it when not.
- A commentary block's prose below the editor re-renders from `draftCode` as the person types (it is the block's content); other types keep showing the stored outputs unchanged.
- Run block stays disabled (ticket 02). No Save action anywhere beyond the disabled Save version.

## Acceptance

1. Given block 2 selected, when Show code is pressed, then a SQL editor with numbered lines shows the block's code above the table; Hide code collapses it; the page has one editor element.
2. Given the editor open on block 2, when a line is added, then row 2's meta reads "Unsaved changes" in amber, the detail flag reads "Unsaved changes" and the head shows "Unsaved changes" next to Save version; selecting block 3 and back shows the edited text; the Copy button copies the edited text.
3. Given the edit removed again (the text equals the stored code), then the three marks disappear.
4. Given an edit present, when the page is reloaded, then the browser asks to leave; after confirming, the code shows the stored text and no mark; given no edit, the reload asks nothing.
5. Given block 1 (commentary) with its code open, when a paragraph is typed, then the prose under the editor shows it and the marks appear.
6. Given `pnpm --filter @titration/web build`, then CodeMirror lands in a separate chunk (the main chunk does not contain `@codemirror`).

## Constraints

- One code editor per page (skill `ui`); CodeMirror only behind the engine adapter (ADR 0012); no diff view.
- No autosave, no Save button, no local storage; the store is the only holder (Decision 4).
- Texts exactly: "Show code", "Hide code", "Unsaved changes".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Saving code (versions); running; proposals; Fix with assistant.
- Editing the title or the type of a block.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: store tests for `setDraftCode`, equality clearing and `hasUnsavedChanges`; page tests for the toggle, the single editor, the three marks and the `beforeunload` registration.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
