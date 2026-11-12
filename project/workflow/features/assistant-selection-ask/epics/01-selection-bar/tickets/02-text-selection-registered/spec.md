# Ticket 02 · Text selection registered

Feature: `assistant-selection-ask` · Epic: `01-selection-bar` · Size: M · Depends on: `01-selection-bar/01-selection-registry`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (the "given" paragraph: where a selection counts and where it does not)
- `docs/design/modules/00-shell/brief.md`, "Walkthrough and why" point 7
- `docs/design/modules/02-analysis/brief.md`, "Selection per block type"
- `docs/design/mockups/shell/Select-Text.dc.html` (the selected sentence inside the block "Interpretation")
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/stores/selection.ts` (ticket 01)
- `apps/web/src/pages/analyses/AnalysisDocument.tsx`, `apps/web/src/pages/analyses/document.ts` (`sectionId`), `apps/web/src/pages/analyses/BlockDetail.tsx`
- `apps/web/src/app.config.ts` (`assistantEnabled`)

## Requirement

Commentary blocks register text selections. On the Analysis Document and in the Editor's block detail, when the person selects text inside the prose of a commentary block, the page writes a selection of kind `text` to the registry:

- `id`: the block's id; `label`: `Selected text`; `excerpt`: the selected string, whitespace collapsed, cut to 500 characters; `anchor`: the bounding rectangle of the selection's last line (`Range.getClientRects()` last rect, or the range's bounding rect when there is one line), in viewport pixels.
- The registration of the kind `text` happens once, when the Analysis pages mount: `registerKind("text", { comment: false, assign: false })`.
- The selection is cleared from the registry when the browser selection collapses or empties, when it leaves the block, when the page unmounts, and when the Assistant is disabled nothing is ever written.
- Not a selection: a range that is not entirely inside one commentary block's prose (it crosses two blocks, starts in a title or a data line, sits in the Assistant dock, the code editor, a form field or the block list); whitespace only.
- On scroll and resize the page calls `moveAnchor` with the new rectangle; the store, not the page, decides what to do with it.

The listening is one hook, `useTextSelection(blockIdOf)` under `apps/web/src/pages/analyses/` (or `apps/web/src/shell/` if it carries no analysis knowledge), where `blockIdOf(node)` finds the enclosing block from a DOM node: on the Document through the section id (`block-<id>`), in the Editor through the block detail's root. Both pages use the same hook; the Document and the Editor only differ in how they resolve the block.

## Acceptance

1. Given the Document of `tests-pending-at-discharge` rendered with the Assistant enabled, when a range inside the prose of block `tests-pending-at-discharge-b8` is selected and `selectionchange` fires, then the registry's `current` is `{ kind: "text", id: "tests-pending-at-discharge-b8", label: "Selected text", excerpt: <the selected sentence>, anchor: <a rectangle> }`.
2. Given the same page, when the range is collapsed, then `current` is `null`.
3. Given a range that starts in block b8's prose and ends in block b6's section, or a range inside a section title, then `current` stays `null`.
4. Given the Editor with block b8 open in the detail, when a range inside the commentary prose is selected, then `current` has `id` `tests-pending-at-discharge-b8`.
5. Given the Assistant disabled (`assistantEnabled` false), when text is selected, then `current` stays `null` and `text` is not registered.
6. Given an excerpt longer than 500 characters, then `excerpt` has 500 characters.
7. `pnpm --filter @titration/web test` passes with tests whose titles contain `text selection`; `check` is green.

## Constraints

- Pages compose library parts and read stores; no custom CSS, no hand-written interactive element (ui skill).
- Pages never call the HTTP client; only `shell/` imports `react-router`.
- Never log the excerpt or the label.
- Do not touch `packages/ui`.

## Out of scope

- Drawing the bar or binding ⌘I (ticket 04).
- Chart point selections (epic 03).
- Table rows, cells, whole blocks (`analysis-assistant-part-2`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
