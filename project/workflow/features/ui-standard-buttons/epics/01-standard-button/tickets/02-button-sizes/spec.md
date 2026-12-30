# Ticket 02 · The six sizes of the button

Feature: `ui-standard-buttons` · Epic: `01-standard-button` · Size: M · Depends on: `01-standard-button/01-corner-and-shadow-tokens`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `packages/ui/src/components/button/button.tsx` (the sizes today: 24, 26, 30, 34 px for text and for icons, and `inline`), its stories, test and fixture; `packages/ui/src/components/icon-button/`
- `packages/ui/src/page/controls.tsx` (the page kit's `Button`)
- Every use of a `size` of `Button` in `packages/ui/src` and `apps/web/src` (about 28 and 223 uses)
- `docs/modules/00-shell/ui-standard-buttons/reference/` (P1, A14, R2 as pictures)

## Requirement

`Button` has the sizes the boards draw and no other. Text: 30 px (the default), 28 px (a tight group), 26 px (a row of a list). Icon: a 32 px square, a 28 px square, a 24 px square. The size without a box (a link inside a sentence) stays. The text sizes of 24 and 34 px and the icon sizes of 30, 26 and 34 px no longer exist. Every use in the library and in the web moves: icon 30 to 28, icon 26 to 24, icon 34 to 32, text 24 to 26, text 34 to 30. An icon button is a square at every size. A size that does not exist is refused by the type check.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given any page of the web, when it is drawn, then every standard button with text is 30, 28 or 26 px high and every standard icon button is a square of 32, 28 or 24 px; the only others are the link without a box and Send in the composer.
2. Given a playbook that is not installed, when the person looks at Install under the title and at Install in a row of the list, then the first is 30 px high and the second 26 px.
3. Given the Button stories in Storybook, when they are drawn, then they show exactly three text heights (30, 28, 26) and three icon squares (32, 28, 24).

## Constraints

- The names of the sizes are the implementer's choice, coherent with the existing ones; the 30 px text size stays the default.
- Stories, fixtures and tests that name a removed size are moved in this ticket so the workspace stays green; the full Storybook pass is ticket `05-guard-and-docs/01-stories-and-geometry`.
- Where a use had a 30 px icon button with a border in the header of an artifact or of a page, it becomes the 32 px one; without a border, the 28 px one.
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A `className` on a `Button` that forces a height or a padding in `apps/web` (epic 04).
- Controls that are not `Button` (epic 02).
- The 34 px Send (ticket `02-library-controls/01-composer`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` and `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
