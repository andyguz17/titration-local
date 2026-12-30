# Ticket 01 · Flat floating pieces

Feature: `ui-standard-buttons` · Epic: `03-floating-pieces` · Size: M · Depends on: `01-standard-button/01-corner-and-shadow-tokens`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `packages/ui/src/components/`: the dropdown menu, select, popover, tooltip, dialog and alert dialog components, `slash-menu/`, `selection-ask/`, `version-line/` and `version-list/` (the version menu), the floating composer of a comment or a task, the menu of the studio's tabs, any toast
- `docs/design/05-pending.md` rows 334 (tooltips and dialogs: built from the rule) and 312

## Requirement

Every piece of the library that floats over the page is flat. It has the surface fill it has today, a 1 px hairline border in the surface border colour, corners of 4 px and no shadow: every menu (the user menu, the version menu, the menu of the studio's tabs, the slash menu, the popup of a select), a popover, the bar over a selection, the floating composer of a comment or a task, a tooltip, a dialog and an alert dialog. The hairline is the only thing that sets the piece apart from what is under it.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the web, when the person opens the menu of the avatar, then the menu has a 1 px border, corners of 4 px or less and no shadow.
2. Given an analysis open on the right, when the version menu is open, then the same holds.
3. Given `/` typed in the composer, then the menu that opens has a 1 px border, corners of 4 px or less and no shadow.
4. Given the pointer resting on an icon button with a tooltip, then the tooltip has a 1 px border, corners of 4 px or less and no shadow.
5. Given the library's own tests, then a dialog, an alert dialog, the bar over a selection and the floating composer are checked for the same three properties.

## Constraints

- A floating piece keeps its marker `data-slot` on the element that carries the border (the validations find it by it or by its role).
- A tooltip keeps its fill and its text colour; only the border, the corner and the shadow follow the rule.
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The bar over a selection and the floating composer as places (`tasks-from-report`, `tasks-from-conversation`, `report-comments`).
- Any fill.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
