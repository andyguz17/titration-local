# Ticket 02 · Editing help: brackets, quotes, indentation, folding

Feature: `code-editor-assist` · Epic: `05-palette-and-editing-help` · Size: M · Depends on: `05-palette-and-editing-help/01-palette-nine-roles`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/design/mockups/analysis/` artboards `Code-Format-States`, `Code-Palette`, `Code-Palette-Dark`, `Code-Problem-Hover`, `Code-Problem-Actions`, `Code-Problem-Python`, `Code-Suggestions`, `Code-Suggestions-More`, `Code-Editing-Help`, and `Workbook-Editor-Code`, `Workbook-Editor-Python`, `Workbook-Manual` (here: `Code-Editing-Help`)
- `packages/ui/src/components/code-editor/` (`code-editor.tsx` shell and bar, `engines/codemirror.tsx` engine, `highlight.ts` Shiki, `syntax.ts` roles, `code-block.tsx`, stories, `code-editor.test.tsx`), in particular `baseExtensions`, the custom in-line line numbers and the marker lane
- `packages/ui/package.json` (CodeMirror packages)
- `packages/ui/README.md`

## Requirement

Add to the CodeMirror engine, for editable and read-only editors alike where it applies: the matching bracket highlighted when the caret is next to a bracket (accent-soft fill with an accent outline, as drawn); brackets and quotes that close themselves and are typed over or deleted as a pair (editable only); Enter keeps the indentation of the line and indents after an opening bracket or a Python `:`; folding of multi-line brackets, objects, arrays and indented Python blocks, with the fold control drawn in the existing 18px marker lane next to the line number (always visible on a line that can fold, chevron down when open, chevron right when folded), a chip on the folded line that reads "N lines", the hidden lines skipped in the numbering, and the standard fold keys. When a line has both a problem mark and a fold control, the problem mark is shown. Add `@codemirror/autocomplete` (for `closeBrackets`) as a direct dependency of `packages/ui` at the version already in the lockfile; the folding and bracket matching come from `@codemirror/language`, already a dependency. Stories for the three cases; fidelity for `Code-Editing-Help`.

## Acceptance

1. With the caret after a `[`, that bracket and its `]` carry the matching-bracket style.
2. Typing `(` in an editable editor inserts `()` with the caret between; typing `)` then moves over it; Backspace between the pair deletes both.
3. Enter after a line ending in `{` or `:` starts the next line one level deeper.
4. A line that opens a multi-line object shows a fold control; activating it hides the inner lines, shows the chip "N lines" and the next visible line number is the one after the closing line.
5. The fold control is a button reachable by keyboard with an accessible name ("Fold" or "Unfold").
6. A read-only editor folds and matches brackets but does not insert closing brackets.
7. Fidelity for `Code-Editing-Help` passes.

## Constraints

- The line numbers stay the engine's own in-line numbers; no separate fold gutter is added.
- No `basicSetup`: extensions stay explicit, and the engine's header comment lists them truthfully (AGENTS.md rule 13).
- Tokens only.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Autocomplete lists (epic 07): `@codemirror/autocomplete` is added here for `closeBrackets` only.
- Search, multiple cursors or any extension not named.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; when `apps/web` is touched, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` too.
- Light and dark, keyboard reachable, focus ring from tokens; no hex, tokens only.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
