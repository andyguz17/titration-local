# Ticket 02 · Fold the proposal into the Analysis canvas, the brief and the design system

Feature: `code-editor-assist` · Epic: `01-design-fold` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `.agents/skills/refine-canvas/SKILL.md` (step 5 "Reconcile, repo first") and `.agents/skills/mockup-artboards/SKILL.md`
- `docs/design/mockups/artboard-contract.md`
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/proposal.py`: the generator of the proposal canvas; its functions `tok`, `ce`, `tip`, `actions`, `ac`, the `PP_CSS` rules and the token values in `.pp-b` (light) and `.pp-bd` (dark) are the agreed design, to be moved into the real generator
- `docs/design/mockups/analysis/build_analysis.py` (`code_editor`, `SQL`, `PY`, `CHART_EDIT`, `CHART_DIFF`, `TABLE_PY`, `b_manual`, `b_python`, `b_proposal`, the `files`, boards and `ROW_TITLES` at the end)
- `docs/design/mockups/design-system/tokens.css`, `tokens.json`, `components/bundle.css` (`.tn-code*`, `.tn-editor*`), `components/CodeEditor/README.md`
- `docs/design/modules/02-analysis/brief.md`, `docs/design/01-design-system.md` (§4 CodeEditor row), `docs/design/03-artifacts.md`, `docs/design/05-pending.md` (row 181)

## Requirement

Reconcile the proposal into the repository, repo first. (1) Design system: set the nine `--sql-*` tokens in `tokens.css` and `tokens.json` to the agreed values, light `keyword #0b5cad, type #00757a, string #a8480a, number #087a1e, operator #1f2937, variable #00757a, comment #66707d, punct #3f3f46, literal #0b5cad`, dark `keyword #7cc9ff, type #5eead4, string #ffab85, number #7ee787, operator #d4d4d8, variable #5eead4, comment #9198a1, punct #c4c4c8, literal #7cc9ff`; comments stay italic, no role is bold. Add to `bundle.css` the editor parts the proposal draws as `.tn-editor*` classes (problem underline, line mark, problem tooltip, actions menu, suggestions list, fold control and folded chip, matching bracket) and document them in `components/CodeEditor/README.md` with the rule "Format after Copy; problems are advisory; suggestions list only what exists". (2) Analysis generator: `code_editor` draws Copy then Format (then Run block when edited); every code sample is the product's real syntax (ChartSpec JSON for charts, `ctx.read`, `ctx.output` and `output(...)` for Python, the SQL of the proposal) coloured with the nine roles, JSON keys in the variable colour; add the nine `Code-*` artboards of the proposal as a new last row titled "The code editor: Format, problems, suggestions, editing help, palette (2026-11-10)"; regenerate, validate with `check_dc.py`, and copy the generated `.dc.html` and `canvas.json` back into `docs/design/mockups/analysis/`. (3) Brief: in `docs/design/modules/02-analysis/brief.md` update walkthrough point 5 and the "one code editor" pattern (bar: language, reads and writes, state, Copy, Format, Run block; problems; suggestions; editing help), the artboards table, the "Design:" line (next canvas version, new artboard count) and add a Decision log row dated 2026-11-10 with the decisions of the feature brief, including "code delivered by the Assistant is formatted, code typed by a person is saved as written". (4) Registry: `docs/design/03-artifacts.md` Analysis row (version, count, dated changelog line naming the proposal canvas and that it is deleted afterwards) and the Design System row (new version, the nine token values changed); `docs/design/01-design-system.md` CodeEditor row; pending row 181 stays open. The orchestrator, not this ticket, publishes the regenerated set to the two canvas URLs and deletes the proposal canvas.

## Acceptance

1. `python -I docs/design/mockups/analysis/build_analysis.py <scratch root>` followed by `python -I docs/design/mockups/check_dc.py <scratch root>` reports every artboard OK, and the generated files equal the ones in `docs/design/mockups/analysis/`.
2. The nine `Code-*` artboards exist in `docs/design/mockups/analysis/` and are listed in its `canvas.json`.
3. Every `an-ce__bar` in the Analysis artboards that has a Copy button has a Format button right after it.
4. No Analysis artboard contains `chart({` or `block("`; chart code is JSON with `"schemaVersion"`.
5. `tokens.css` holds `--sql-keyword: #0b5cad` and `--sql-string: #a8480a` in the light block and `--sql-keyword: #7cc9ff` and `--sql-string: #ffab85` in the dark block; `tokens.json` agrees.
6. The Analysis brief has a Decision log row dated 2026-11-10 that names Format and the palette, and its "Design:" line names the new version; `03-artifacts.md` names the same version.

## Constraints

- Artboards never inline hex: the colours change in the tokens only.
- Sample data stays Northgate Health, Q3 2026; never invent numbers an artboard already has.
- Frame titles are at most 120 characters.
- No screenshots in the repository (AGENTS.md rule 5).
- Vocabulary (AGENTS.md rule 9): the Assistant, a Conversation, Save version, transform, Organization; never "chat", "commit", "mapping", "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Publishing to any canvas and deleting the proposal canvas (the orchestrator does both after this ticket validates).
- Regenerating the Transforms, CDS Hooks, Explore or Report canvases (pending row 181).
- Any file under `packages/` or `apps/`.

## Definition of done

- `python -I docs/design/mockups/check_dc.py <root>` is clean for every changed mockup folder.
- English everywhere; vocabulary of AGENTS.md rule 9.
- Nothing committed; the report lists the files touched.
