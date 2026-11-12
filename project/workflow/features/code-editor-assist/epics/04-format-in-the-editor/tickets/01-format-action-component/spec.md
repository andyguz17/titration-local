# Ticket 01 · The Format action of the code editor

Feature: `code-editor-assist` · Epic: `04-format-in-the-editor` · Size: M · Depends on: `01-design-fold/02-fold-canvas-and-brief`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/design/modules/02-analysis/brief.md`, walkthrough point 5 "Code", "Patterns fixed here for every module" and the Decision log row of this feature
- `docs/design/mockups/analysis/` artboards `Code-Format-States`, `Code-Palette`, `Code-Palette-Dark`, `Code-Problem-Hover`, `Code-Problem-Actions`, `Code-Problem-Python`, `Code-Suggestions`, `Code-Suggestions-More`, `Code-Editing-Help`, and `Workbook-Editor-Code`, `Workbook-Editor-Python`, `Workbook-Manual` (here: `Code-Format-States`, `Workbook-Manual`)
- `packages/ui/src/components/code-editor/` (`code-editor.tsx` shell and bar, `engines/codemirror.tsx` engine, `highlight.ts` Shiki, `syntax.ts` roles, `code-block.tsx`, stories, `code-editor.test.tsx`)
- `packages/ui/README.md` ("Entry points", "Work on it", fidelity)
- `docs/decisions/0012-helios-ui-component-library.md`

## Requirement

Add to the code editor of `@helios/ui` the Format action as the artboard `Code-Format-States` draws it. A new part `CodeEditorFormat`, placed by the app after `CodeEditorCopy` and before Run block, is a button labelled "Format" with the title "Format (Shift+Alt+F)". It takes an async `format(code)` that resolves to `{ code }` or to a failure `{ kind: "syntax", line, message }` or `{ kind: "unavailable" }`. States: at rest; busy (the button uses the library's busy state, disabled, while the promise is pending; a second request is ignored); done (the editor's value becomes the answer through the same change path as typing, so the app's edited state applies; when the answer equals the value nothing changes and nothing is announced); syntax failure (the value is untouched, the bar's status shows "Not formatted · syntax error on line N" in the danger colour, and line N carries the problem mark in the marker lane until the next edit); unavailable (the status shows "Could not format · try again" until the next edit or the next Format). The engine handles Shift+Alt+F (and Shift+Option+F on macOS) when the editor has focus and a Format part is mounted, and keeps the caret on the same line where possible. The part renders nothing when the editor is read-only. Status changes are announced politely to assistive technology. Add stories for the four states and tag none of them `inferred`; add the fidelity target for `Code-Format-States`.

## Acceptance

1. Storybook shows the editor with Copy then Format; the four states match the artboard in light and dark.
2. A test shows: pressing Format calls `format` with the current value and replaces the value with the answer through `onValueChange`; an equal answer does not call `onValueChange`.
3. A test shows the syntax failure leaves the value untouched, shows the text "Not formatted · syntax error on line 3" and marks line 3.
4. A test shows Shift+Alt+F in the engine triggers the same path, and that a read-only editor renders no Format button and ignores the shortcut.
5. `pnpm --filter @helios/ui fidelity -- Code-Format-States` (or the name the fidelity script gives the target) passes.

## Constraints

- The library draws, the app composes: the part knows nothing about the titration service.
- No modal, no toast: status lives in the bar of the editor.
- Copy: "Format", "Not formatted · syntax error on line N", "Could not format · try again"; nothing else.
- One code editor: no second component (ui skill).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Calling the service (ticket 02).
- Problem marks from diagnostics (epic 06) beyond the single line mark of a Format failure.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; when `apps/web` is touched, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` too.
- Light and dark, keyboard reachable, focus ring from tokens; no hex, tokens only.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
