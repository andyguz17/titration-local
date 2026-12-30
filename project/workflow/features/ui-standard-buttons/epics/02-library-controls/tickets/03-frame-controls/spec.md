# Ticket 03 · The frame of the application

Feature: `ui-standard-buttons` · Epic: `02-library-controls` · Size: M · Depends on: `01-standard-button/02-button-sizes`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `packages/ui/src/components/sidebar/`, `topbar/`, `brand/`, `tabs/` (`segmented-variants.ts`, `toggle.tsx`, `mode-switch.tsx`), the avatar component
- `apps/web/src/shell/Shell.tsx` (the reference composition) and the user menu trigger

## Requirement

The frame follows the standard. New conversation in the menu and in the rail, every button of the rail, every item of the menu, the theme toggle, the bell and the other buttons of the top bar have 4 px corners; New conversation and the selected item of the menu cast no shadow; the theme toggle is not a circle. The segmented control (Visual and Source, All and Installed), the mode switch and a tab have 4 px corners at the height they have today. The avatar stays round: it is the one circle of the product, and it is marked so a check can tell it apart (`data-slot` containing `avatar` on the round element).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the web with the menu open, when it is drawn, then no control of the menu or the top bar has a corner over 4 px or a shadow, the avatar aside.
2. Given the menu folded to the rail, then the same holds for every button of the rail.
3. Given the top bar, then the avatar is a circle and the theme toggle is not.
4. Given Playbooks with its All and Installed control, then each option has corners of 4 px or less.
5. The same holds in the dark theme.

## Constraints

- Sizes of the frame's controls stay (the items of the menu, the buttons of the rail).
- No fill of the menu, the rail or the top bar changes (`ui-two-tone-surfaces`).
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The folder tabs of the studio and of the Library (`playbook-studio-tabs`, `library-analyses-by-playbook`).
- The menu the avatar opens: epic 03.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` and `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
