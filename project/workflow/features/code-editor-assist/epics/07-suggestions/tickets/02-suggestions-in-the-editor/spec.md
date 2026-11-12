# Ticket 02 · Suggestions in the editor, per language

Feature: `code-editor-assist` · Epic: `07-suggestions` · Size: M · Depends on: `07-suggestions/01-suggestions-endpoint`, `06-problems-in-the-code/03-problems-component`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/design/modules/02-analysis/brief.md`, walkthrough point 5 "Code", "Patterns fixed here for every module" and the Decision log row of this feature
- `docs/design/mockups/analysis/` artboards `Code-Format-States`, `Code-Palette`, `Code-Palette-Dark`, `Code-Problem-Hover`, `Code-Problem-Actions`, `Code-Problem-Python`, `Code-Suggestions`, `Code-Suggestions-More`, `Code-Editing-Help`, and `Workbook-Editor-Code`, `Workbook-Editor-Python`, `Workbook-Manual` (here: `Code-Suggestions`, `Code-Suggestions-More`)
- `packages/ui/src/components/code-editor/` (`code-editor.tsx` shell and bar, `engines/codemirror.tsx` engine, `highlight.ts` Shiki, `syntax.ts` roles, `code-block.tsx`, stories, `code-editor.test.tsx`)
- `apps/web/src/pages/analyses/BlockDetail.tsx`, `apps/web/src/services/analyses/index.ts`, `apps/web/src/stores/analyses.ts`
- `packages/ui/package.json` (`@codemirror/autocomplete`, added by epic 05)

## Requirement

Suggestions in the code editor, in two parts. Library: the engine takes a `suggest` function `(context) => groups | null`, where the context gives the language, the text before the caret on its line, the whole text and the caret position, and each group has a label and items (`label`, `detail`, `apply`); it opens the list under the caret, as the artboards draw it (group labels, mono names, detail at the right, the first item selected), while the person types where the function answers and on Ctrl+Space; arrows move, Enter or Tab applies, Esc closes; a group can instead carry a single `message` shown as one muted line; nothing is listed when the function answers null or no item matches the typed prefix (matching is by prefix, case-insensitive). The engine never suggests keywords or anything of its own. App, in an analysis only: when a block's code opens, the page reads `GET /analyses/{id}/blocks/{blockId}/code-resources` once (and again after a run of the analysis ends) and builds the function. SQL: after `from` or `join` and a space, the group "Views"; after `<name>.` where the name is a view or an alias declared in the statement (`from v alias`, `from v as alias`, `join v alias`), the group "Columns of <view>" with the column type as detail; when `viewsAvailable` is false, the message "Views are not available right now" in place of the views. Python: inside the quotes of `ctx.read("`, the groups "Outputs of earlier blocks" (tables only, detail "table · block N") then "Views"; inside `ctx.output("`, "Outputs of earlier blocks" with every kind (detail "<kind> · block N"). Chart JSON: inside the string value of `"datasetId"`, the group "Tables of earlier blocks" (detail "block N"); inside the string value of `"field"`, `"idField"` or `"partialField"`, "Columns of <the datasetId of the spec>" when that output's columns are known. Applying an item writes the name only, replacing the typed prefix. Transforms and CDS Hooks pass no function. Stories and fidelity for the two artboards.

## Acceptance

1. Typing `from ` in a Query block opens a list labelled "Views" with the Organization's views; typing two letters narrows it; Enter writes the selected name; Esc closes it with nothing written.
2. After `from <view> e`, typing `e.` lists "Columns of <view>" with types.
3. In a Compute block after a table-producing block, typing `ctx.read("` lists "Outputs of earlier blocks" with "table · block N" and then "Views".
4. In a Chart block, Ctrl+Space inside the quotes of `"datasetId": ""` lists "Tables of earlier blocks".
5. Typing a letter in the middle of a SQL expression where no resource goes opens no list.
6. With `viewsAvailable` false, `from ` shows the single line "Views are not available right now".
7. The list is announced as a listbox and is fully operable by keyboard.
8. Fidelity for `Code-Suggestions` and `Code-Suggestions-More` passes.

## Constraints

- Only resources that exist: no keywords, functions or snippets (decision 10).
- The list changes nothing until the person applies an item.
- One read of the resources per opened block; no request per keystroke.
- Copy: "Views", "Columns of <view>", "Outputs of earlier blocks", "Tables of earlier blocks", "Views are not available right now", "table · block N".
- Tokens only; light and dark from the theme.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Suggestions in Transforms, CDS Hooks or Explore.
- Suggestions of parameters, keywords or pandas members.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; when `apps/web` is touched, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` too.
- Light and dark, keyboard reachable, focus ring from tokens; no hex, tokens only.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
