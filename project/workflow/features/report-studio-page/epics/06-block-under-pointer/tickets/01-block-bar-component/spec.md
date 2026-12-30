# Ticket 01 · The block of a page with its bar

Feature: `report-studio-page` · Epic: `06-block-under-pointer` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md` (procedure, the component table to keep current; icon buttons as `ui-standard-buttons` left them) and `packages/ui/README.md` (fixture, stories, tests, fidelity)
- `docs/decisions/0012-helios-ui-component-library.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (decision 2; settled by logic 3, 5, 6, 10) and `docs/modules/03-report/report-studio-page/brief.md` (S5, Acceptance)
- Boards: `docs/design/mockups/conversation-first/project/Report-Parts.dc.html`; pictures `docs/modules/03-report/report-studio-page/reference/Report-Parts.png`, and the decided option `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/proposal/Text-A-Typed.png`, `Text-A-Assistant.png` (markup in `proposal/project/Text-A-Typed.dc.html`, `Text-A-Assistant.dc.html`)
- Styles: `docs/design/mockups/conversation-first/project/conversation-first.css`, the rules `.px-blk`, `.px-blk.is-on`, `.px-blk__tools`, `.px-blk__tools span`, `.px-blk__tools .cv-round`
- What exists: `packages/ui/src/components/document-view/document-report.tsx` (the page of paper the block sits in) with its fixture, stories and test; `packages/ui/src/components/block/block.tsx` (the block of the earlier analysis: a different part, do not extend it); `packages/ui/src/icons/` (`ChevronUpIcon`, `ChevronDownIcon`, `TrashIcon`); the button and tooltip components the skill names

## Requirement

One part of the page of paper in `@helios/ui`, with a fixture, stories and tests, listed in the component table of `.agents/skills/ui/SKILL.md`: a block of a page that shows its controls while it is under the pointer or holds the keyboard focus.

1. At rest the block draws its content and nothing else: no outline, no bar, no space kept for them.
2. Under the pointer, or with the keyboard focus on the block or inside it: a 1 px accent outline around the content, set off from it, and a bar above the block's top right corner. The bar is one line: an optional label in small muted text, then three icon buttons in this order, with these names and tooltips: `Move up`, `Move down`, `Take out of the report`. The bar has a hairline border, 4 px corners, the page's background and no shadow. The bar is a group named for a screen reader.
3. The label is what the caller gives: `From the analysis`, `Written by the Assistant`, or none. With none the bar holds the three buttons only.
4. Each button calls the caller once per press. The caller can show Move up off and Move down off separately, and all three off together; a button shown off does nothing when pressed and says so to a screen reader.
5. Only one block shows the outline and the bar at a time. Moving the pointer from the block to its bar keeps both showing, so the buttons can be reached and pressed.
6. A typed text inside the block keeps its own border and its tag `Typed by you`; the bar sits above its top right corner the same way (board Text-A-Typed).
7. The caller can turn the controls off entirely: the block then never shows the outline or the bar.
8. Light and dark from the theme; colours and sizes only through the theme contract; the buttons are the library's icon buttons at the size the board draws (24 px, no border of their own).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the block at rest in its story, then no outline and no bar show.
2. Given the pointer over the block, or the keyboard focus on it, then a 1 px accent outline shows and the bar shows above the top right corner with, on one line, the label and three buttons named `Move up`, `Move down`, `Take out of the report`, each with that tooltip.
3. Given the label `From the analysis`, `Written by the Assistant` or none, then the bar reads that label or holds the buttons alone.
4. Given a button is pressed, then the caller is called once with that action; given Move up is off, then pressing it calls nothing, and the same for Move down and for all three off.
5. Given two blocks on a page and the pointer over one, then the other shows neither outline nor bar; given the pointer away from both, then neither shows.
6. Given the controls are turned off, then pointing at the block and focusing it show nothing.
7. The component folder holds a `*.fixture.tsx`, a `*.stories.tsx` and a `*.test.tsx`; the stories show: at rest, under the pointer with `From the analysis`, with `Written by the Assistant`, a typed text with no label, Move up off, Move down off, all off; states no board draws are tagged `inferred`.
8. `.agents/skills/ui/SKILL.md` lists the part in its component table.
9. `pnpm --filter @helios/ui check`, `test`, `build` and `fidelity -- --all` are green.

## Constraints

- AGENTS.md rule 10: only what the boards and decision 2 draw. No tick, no checkbox, no drag handle, no overflow menu, no modal, no popover, no card, no shadow.
- Exact copy: `From the analysis`, `Written by the Assistant`, `Move up`, `Move down`, `Take out of the report`. The labels are given by the caller; the three button names belong to the part.
- AGENTS.md rule 9: Assistant, Conversation; never "chat".
- No mocked data, no example data and no compared magic strings in product code; sample content lives in the story or fixture file.
- The part holds no report logic: no HTTP, no store, no knowledge of versions.
- A missing or wrong part is fixed in `packages/ui` with its fidelity check, never restyled in the app (skill `ui`).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Wiring to the report page, the version per press, `Moved · <title>` and `Removed · <title>`, which block is first or last: ticket `02-move-and-take-out`.
- When the controls are off on the report page: ticket `03-controls-off`.
- The place for text and the typed text: epic `05-places-and-typing`.
- The + between blocks and its picker: `report-studio-add-part`.
- Touch: pending row 343.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; `pnpm --filter @helios/ui build` and `pnpm --filter @helios/ui fidelity -- --all` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
