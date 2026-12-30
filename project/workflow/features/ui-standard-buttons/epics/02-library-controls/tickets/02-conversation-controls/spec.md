# Ticket 02 · The controls of a conversation

Feature: `ui-standard-buttons` · Epic: `02-library-controls` · Size: M · Depends on: `01-standard-button/02-button-sizes`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `packages/ui/src/components/`: `suggestions/`, `starter-tiles/`, `playbook-questions/`, `slash-menu/`, `context-chip/`, `value-chip/`, `document-chip/`, `list-search/`, `activity-log/`, `trace/`, `turn-status/`, `options-pages/`, `file-drop/`, and the chip, tag, input, textarea, checkbox and number tile components
- `docs/design/mockups/conversation-first/project/conversation-first.css`, the rules under "The standard of the application"

## Requirement

Every control a person meets in a conversation and on Start follows the standard: a suggestion under an answer, a question of a playbook on Start, a starter, a row of the slash menu, a tag, a chip and its small close, the search field of a list, a text field, a checkbox, a number tile, the place to drop a file. Each has corners of 4 px or less and no shadow; none is a pill. Each keeps the height and the text size it has today. A text-only action (show the steps, the status of a turn) keeps its look and gets the focus outline of `Button` where it has none.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given Start, when it is drawn, then no control on it has a corner over 4 px or a shadow.
2. Given an answer of the Assistant with suggestions under it, then each suggestion has 4 px corners.
3. Given the composer with `/` typed, then each row of the menu that opens has corners of 4 px or less.
4. Given the Library with its search field, then the field has 4 px corners.
5. Given any text-only action of an answer, when it takes the keyboard focus, then a focus outline is visible.

## Constraints

- A control that is a plain button with the standard look uses `Button`; one with its own look (a suggestion, a question tile) keeps its recipe and reads the corner from the tokens, never a number written by hand.
- The hover and the copy of each control stay.
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The rows of answers of a question of the Assistant (`assistant-question-box`).
- The person's bubble, the "You chose" line, the picture sent.
- The menu that the slash opens as a floating piece: its border and shadow are epic 03.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
