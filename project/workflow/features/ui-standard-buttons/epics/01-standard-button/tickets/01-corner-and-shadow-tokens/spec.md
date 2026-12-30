# Ticket 01 · The corner and the shadow of the standard

Feature: `ui-standard-buttons` · Epic: `01-standard-button` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `docs/design/mockups/design-system/tokens.json`, `tokens.css`, `components/bundle.css` (lines 41 to 112), `components/Button/` and `components/IconButton/` (README and preview), `docs/design/mockups/design-system/README.md` (lines 82 to 89), `docs/design/01-design-system.md` (line 25)
- `packages/ui/src/themes/helios.css`, `packages/ui/src/styles/styles.css`, `packages/ui/scripts/build-theme.mjs` (`pnpm --filter @helios/ui theme` regenerates the theme from `tokens.json`)
- `apps/web/src/theme.css` (the app's copy of the same tokens)
- `packages/ui/src/components/button/` (component, test, stories, fixture) and `packages/ui/src/components/icon-button/`

## Requirement

The standard of the application reaches the tokens every control reads. The corner tokens of a button, an input, a small control and a pill are 4 px. The surface shadow and the dialog shadow are none. This holds in the design system files (tokens, `bundle.css`, the Button and IconButton folders with their previews and READMEs, the two documents that state 9 px), in the library theme regenerated from them, and in the web's copy. `Button` in every variant has the 4 px corner and casts no shadow, at rest and on hover; the primary variant is filled with the strong accent with the text that goes on the accent and has no glow; a variant with a border has a 1 px hairline that turns accent on hover; a disabled button is the same shape at lower opacity. The light and the dark theme get the same values.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given any page of the web, when the page is drawn, then every standard button has corners of 4 px and no shadow, in the light and in the dark theme.
2. Given Playbooks with a playbook that is not installed, when the person looks at Install, then it is filled with the accent colour, with light text, 4 px corners and no shadow, also under the pointer.
3. Given a button with a border (New playbook on Playbooks), when the pointer is over it, then its border is 1 px wide and takes the accent colour.
4. Given the Button and IconButton stories in Storybook, when they are drawn, then no button has a corner over 4 px or a shadow.

## Constraints

- The card corner token and every colour token stay as they are.
- A preview of the design system that changes is changed in its source (`bundle.css`, the folder's preview), never patched in a fixture with `referencePatch`.
- Every component fixture whose preview moves with the tokens still passes `fidelity -- --all`; a component that sets its own corner or shadow by hand is left to epics 02 and 03, but must stay green here.
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The sizes of `Button` (ticket 02).
- Components that set a corner or a shadow by hand (epics 02 and 03).
- Any background or fill.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` and `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
