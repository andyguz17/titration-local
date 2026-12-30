# Ticket 01 · The composer under the standard

Feature: `ui-standard-buttons` · Epic: `02-library-controls` · Size: S · Depends on: `01-standard-button/02-button-sizes`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `packages/ui/src/components/composer/` (the box has 14 px corners and a shadow; the tools are 26 px with 6 px corners; Send is 28 px with 8 px corners)
- Reference boards A14 `Proposed` and R2 `Report-Parts` in `docs/design/mockups/conversation-first/project/`

## Requirement

The composer follows the standard. Its box has 4 px corners and no shadow. Send is a 34 px square filled with the strong accent, with 4 px corners and no shadow. Stop has 4 px corners and no shadow. Attach and each choice of an analysis in the bar of the composer (period, hospital, service) are 30 px high with a 1 px hairline border, 4 px corners and 12 px medium text.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given Start, when the composer is drawn, then its box has corners of 4 px and no shadow.
2. Given Start, then Send is 34 by 34 px, filled with the accent colour, with 4 px corners and no shadow.
3. Given Start, then Attach is 30 px high with a 1 px border and 4 px corners.
4. Given a turn of the Assistant in progress, then Stop has 4 px corners and no shadow.

## Constraints

- Send and Stop keep their behaviour, their accessible names and their disabled and busy states.
- The box of the composer keeps the marker `data-slot="composer-box"` (the validations find it by it).
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The floating composer of a comment or a task as a place (`report-comments`, `tasks-from-report`); its flatness is epic 03.
- The background of the composer.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
