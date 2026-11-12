# Ticket 03 · Problems in the editor: marks, message and actions

Feature: `code-editor-assist` · Epic: `06-problems-in-the-code` · Size: M · Depends on: `05-palette-and-editing-help/02-editing-help`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/design/modules/02-analysis/brief.md`, walkthrough point 5 "Code", "Patterns fixed here for every module" and the Decision log row of this feature
- `docs/design/mockups/analysis/` artboards `Code-Format-States`, `Code-Palette`, `Code-Palette-Dark`, `Code-Problem-Hover`, `Code-Problem-Actions`, `Code-Problem-Python`, `Code-Suggestions`, `Code-Suggestions-More`, `Code-Editing-Help`, and `Workbook-Editor-Code`, `Workbook-Editor-Python`, `Workbook-Manual` (here: `Code-Problem-Hover`, `Code-Problem-Actions`, `Code-Problem-Python`)
- `packages/ui/src/components/code-editor/` (`code-editor.tsx` shell and bar, `engines/codemirror.tsx` engine, `highlight.ts` Shiki, `syntax.ts` roles, `code-block.tsx`, stories, `code-editor.test.tsx`), in particular the marked-lines field and the marker lane
- `packages/ui/src/components/dropdown-menu/dropdown-menu.tsx` (the menu look)
- `packages/ui/package.json`

## Requirement

Give the code editor of `@helios/ui` a way to show problems. The engine takes `problems` (each: line, column, endLine, endColumn, message, and `actions`, a list of `{ label, run }` the app builds) and draws, as the artboards show: a wavy danger underline on the span; a danger mark in the marker lane of the first line of each problem (it wins over a fold control); a tooltip on hover or on keyboard focus of the span with the message in the mono face and, when the problem has actions, the hint "Ctrl+. for actions"; and an actions menu, opened with Ctrl+. (Cmd+. on macOS) when the caret is inside a problem's span or by a right click on the span, that shows the message, a separator and the actions, is navigable with the arrow keys, runs an action with Enter or a click and closes with Esc or a click outside. A right click anywhere else keeps the browser's own menu. The bar gets a status part `CodeEditorProblems` that reads "1 problem" or "N problems" in the danger colour and renders nothing at zero; it sits before the edited state. Problems are positions in the current text: the app replaces the list; the editor drops the marks of a problem as soon as its span is edited. Add `@codemirror/lint` as a direct dependency at the version in the lockfile, or draw with the engine's own decorations if that matches the artboards more closely; say which in the report. Stories for hover, actions and the Python cases; fidelity for the three artboards.

## Acceptance

1. A story with one problem shows the underline, the lane mark and "1 problem" in the bar.
2. Hover or keyboard focus on the span shows the message and "Ctrl+. for actions"; a problem without actions shows the message only.
3. Ctrl+. with the caret in the span opens the menu with the message and the actions in order; Enter runs the focused action; Esc closes it and returns focus to the editor.
4. A right click on the span opens the same menu and suppresses the browser menu; a right click elsewhere does not suppress it.
5. Editing inside the span removes that problem's marks without waiting for the app.
6. The menu and tooltip are announced to assistive technology (role tooltip, role menu with an accessible name).
7. Fidelity for `Code-Problem-Hover`, `Code-Problem-Actions` and `Code-Problem-Python` passes.

## Constraints

- The tooltip, the actions menu and the suggestions list are the editor's own affordances and the only floating elements it adds (Decision log of the Analysis brief); no modal.
- Copy: "1 problem", "N problems", "Ctrl+. for actions"; action labels come from the app.
- The library knows nothing about the service or the Assistant.
- Tokens only; light and dark from the theme.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Fetching problems (ticket 04).
- Suggestions (epic 07).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; when `apps/web` is touched, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` too.
- Light and dark, keyboard reachable, focus ring from tokens; no hex, tokens only.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
