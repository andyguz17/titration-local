# Ticket 01 · The block of options and one option in `@helios/ui`

Feature: `assistant-options` · Epic: `03-options-in-the-page` · Size: M · Depends on: `01-design-fold/01-boards-in-place`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/brief.md` (decisions 2, 3, 6, 7, 9 to 13)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/proposal/P1-Options-In-Place.png`, `P2-Chosen.png`, `P3-Cancelled.png` and, once ticket `01-design-fold/01` is done, `docs/design/mockups/conversation-first/project/Options.dc.html` with the rules it uses in `conversation-first.css`
- `packages/ui/README.md` ("Page kit", "Artifact parts", "Work on it")
- `packages/ui/src/components/form-controls/checkbox.tsx`, `button/button.tsx`, `badge/badge.tsx`, `card/card.tsx` (its restriction), `figure/figure.tsx`, `packages/ui/src/icons/generated.tsx` (`AgentSparkIcon`)
- `packages/ui/src/page.ts`, `packages/ui/src/page/page-scope.ts`

## Requirement

Two parts of `@helios/ui`, with stories, fixtures and tests like every component of the library, drawn to board A20 as regenerated.

- The block of options: a dashed accent border with, on its top edge, the label with the Assistant's star "The Assistant is waiting for your choice · not in the analysis yet"; a heading; a line under it; the options in two columns of equal width; a foot with the line "Drawn with your data. Hover a chart to read its values." at the left and, at the right, Cancel, Add all and the primary button; under a hairline, the field "None of these? Say what to try: other kinds of chart, other colours, another grouping" with the button "More options", both disabled.
- One option: a box with a tick box, the name in bold, the "best for" line smaller and muted, and a slot for its drawing. Pressing anywhere on the box ticks or unticks it; it is reachable and operable with the keyboard. Ticked: accent border and faint accent tint. An option with an empty slot is still a whole option.
- The primary button reads "Add the N chosen" with N the count of ticked options ("Add the 1 chosen" with one); with none it reads "Add the chosen" and is disabled.
- The block reports three things to whoever uses it: add (with the ids ticked, in the order shown), add all (every id, in the order shown), cancel. It can be told that an answer is being sent; then its three buttons and the tick boxes are disabled.
- 2 to 6 options; an odd count leaves the last cell of the second column empty.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Storybook has stories for the block with 4 options none ticked, 2 ticked, 3 options, 6 options, and sending; and for one option ticked and unticked.
2. Given 4 options none ticked, then the primary button is disabled and reads "Add the chosen"; when one is pressed anywhere on its box, it reads "Add the 1 chosen"; with two, "Add the 2 chosen".
3. Pressing Add reports the ticked ids in the order shown; Add all reports every id; Cancel reports cancel.
4. The field for more and "More options" are disabled in every story.
5. The library's fidelity check passes for the new parts in light and dark.

## Constraints

- Tokens, never hex. No modal, no popover.
- Use `Button`, `Checkbox` and the star icon of the library; `Card` is not used (its own restriction).
- The parts are not added to the page scope: the Assistant must not be able to write them in a page. `pnpm --filter @helios/ui check` (page-scope schema current) stays green.
- Copy exactly as written here.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Drawing options from an offer, the frame, the web (next tickets).
- Restyling `Button` (`ui-standard-buttons`).
- The not-possible form of an option (`assistant-more-options`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
