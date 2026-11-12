# Ticket 01 · The nine roles and the new palette in both highlighters

Feature: `code-editor-assist` · Epic: `05-palette-and-editing-help` · Size: M · Depends on: `01-design-fold/02-fold-canvas-and-brief`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/design/mockups/analysis/` artboards `Code-Format-States`, `Code-Palette`, `Code-Palette-Dark`, `Code-Problem-Hover`, `Code-Problem-Actions`, `Code-Problem-Python`, `Code-Suggestions`, `Code-Suggestions-More`, `Code-Editing-Help`, and `Workbook-Editor-Code`, `Workbook-Editor-Python`, `Workbook-Manual` (here: `Code-Palette`, `Code-Palette-Dark`)
- `docs/design/mockups/design-system/tokens.css` (the values folded by epic 01)
- `packages/ui/src/themes/helios.css` (the nine `--code-*` variables, light and dark), `packages/ui/src/styles/styles.css` (`--color-code-*`)
- `packages/ui/src/components/code-editor/` (`code-editor.tsx` shell and bar, `engines/codemirror.tsx` engine, `highlight.ts` Shiki, `syntax.ts` roles, `code-block.tsx`, stories, `code-editor.test.tsx`), in particular `codeHighlighting`, `jsonKeyHighlighting`, `heliosTheme` and the role placeholders of `highlight.ts`
- `apps/web/src/theme.css` (copied from the library theme; regenerate it the way `apps/web/README.md` or the ui skill "Consumer setup" says)
- `packages/ui/src/components/code-editor/code-block.stories.tsx` (`AllRoles`)

## Requirement

Make the editor and read-only code draw the same nine roles with the agreed palette. Set the nine `--code-*` variables of the library theme to the values of the design system tokens (light and dark, as folded by epic 01) and regenerate the app's theme copy. The CodeMirror highlighter maps: keywords to keyword; type names to type; strings, regular expressions and characters to string; numbers to number; operators to operator; SQL `:parameters` and JSON property names to variable; comments to comment (italic); punctuation, brackets and separators to punctuation; `null`, `true`, `false`, `None`, `True`, `False` to literal. Function and plain names stay in the text colour. The Shiki side maps its scopes to the same roles so that the same source gives the same role per token in `CodeBlock`; where the two grammars disagree on a token, the editor's reading wins and the Shiki mapping is adjusted. No role sets a font weight. Update the engine's header comment, which says only four roles are coloured. `CodeDiff` stays uncoloured.

## Acceptance

1. In Storybook, the editor story with SQL and the `CodeBlock` story with the same SQL show the same colour for every token class, in light and in dark.
2. A test asserts, for one SQL, one Python and one JSON sample, the role class of a keyword, a string, a number, an operator, a parameter or JSON key, a comment, a bracket and a literal in the CodeMirror engine.
3. A test asserts `highlightCode` gives the same roles for the same three samples.
4. The computed colour of a keyword in the light theme is `rgb(11, 92, 173)` and of a string `rgb(168, 72, 10)`; in dark `rgb(124, 201, 255)` and `rgb(255, 171, 133)`.
5. No syntax span has a font weight above the editor's base weight.
6. Fidelity for `Code-Palette` and `Code-Palette-Dark` passes.

## Constraints

- Tokens, never hex, in components; the hex values live in the theme file only.
- Components carry no dark-mode overrides: light and dark come from the theme (ADR 0012).
- The History diff keeps red and green only.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- New roles or colours beyond the nine.
- Colouring function names, view names or columns.
- `apps/mvp`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; when `apps/web` is touched, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` too.
- Light and dark, keyboard reachable, focus ring from tokens; no hex, tokens only.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
