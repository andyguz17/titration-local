# Ticket 01 · The parts the Tasks page needs in the library

Feature: `tasks-page` · Epic: `02-tasks-page` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0012-helios-ui-component-library.md`
- `docs/design/modules/07-tasks/brief.md` (Decision log 2026-11-11) and the version 5 artboards in `docs/design/mockups/tasks/`: `Main`, `Mine-Empty`, `Search`, `New-Task`, `New-Task-About`, `Edit-Task`, `Point-At`, `Task-Done`
- `docs/modules/07-tasks/tasks-page/brief.md`, section "Components from `@helios/ui`"
- `packages/ui/src/screens/tasks-main.screen.tsx` and its stories; `packages/ui/src/components/list-detail/`, `tabs/segmented.tsx`, `form-controls/combobox.tsx`, `list-search/`, `command/`

## Requirement

`@helios/ui` can compose every version 5 Tasks artboard from its exports. Check each item against the library first; add or extend only what is missing, each with a story and a test, matching the artboard:

1. A segmented item that is disabled and carries a hint (Team: "Team arrives when more people can sign in"), reachable by keyboard for the hint and never selectable.
2. A list item's date flag in its warning form (the amber "by Thu · tomorrow") beside the plain form.
3. The detail head in two lines: the title, then a row with the status control on the left and actions on the right.
4. The About line of a generic reference: kind icon, kind word, name and an Open link; and its empty form "Not about anything in the app · Point it at something" where the second part is an action.
5. The Done band: an icon, "Done by <name> · <when>", an optional version with "Open that version", and one action on the right (Reopen).
6. The typeahead of About: a closed field showing a choice with its kind icon and an × to clear it; focused, a text field with a popup under it holding grouped rows (kind icon and name, the hit marked with the list search's highlight), an active row, and a muted hint row; keyboard: arrows move, Enter chooses, Escape closes. No cap on rows; the popup scrolls.
7. A form field in its disabled form showing a value (For).

`screens/tasks-main.screen.tsx` and its story follow the version 5 `Main` artboard.

## Acceptance

1. `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green and the tests name the new parts.
2. `pnpm --filter @helios/ui build` succeeds.
3. Storybook builds and lists a story for each of the seven items; among their titles and names the words "Tasks", "Typeahead", "Band" and "Disabled" each appear at least once. The Tasks main screen story shows: Tasks last in Work with a count, the search above the list, Team greyed, the two-line detail head, the generic About line.

## Constraints

- Tokens only, no hex colours; no hand-rolled `<button>` or `<input>` outside the library's own primitives; light and dark through the tokens.
- No modal and no content popover: the typeahead popup is the one floating surface, as a combobox.
- Extend an existing component before adding one; state in the report which of the seven already existed.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Anything in `apps/web`.
- A date picker; avatars and the Everyone filter.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
