# Ticket 01 · Storybook shows the standard

Feature: `ui-standard-buttons` · Epic: `05-guard-and-docs` · Size: S · Depends on: `01-standard-button/02-button-sizes`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (whole file; lines 109 to 124 bind every change)
- `docs/modules/00-shell/ui-standard-buttons/brief.md` (Behaviour, States, Acceptance, Design gaps with the answers of 2026-12-15)
- `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/brief.md`, "Decisions from the briefing"
- `docs/design/mockups/conversation-first/gen/after_demo/standard.css` (the standard rule; its lines about backgrounds belong to `ui-two-tone-surfaces`)
- `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/README.md` ("Work on it", fidelity, rules)
- `packages/ui/src/components/button/button.stories.tsx` (Primary, Variants, States, WithIcons, Sizes, InferredSizes, SmallIconButtons, InlineLink), `packages/ui/src/components/icon-button/icon-button.stories.tsx`, `packages/ui/src/components/toolbar/button-group.stories.tsx`
- `packages/ui/src/foundations/geometry.stories.tsx`, `packages/ui/src/foundations/theming.mdx`

## Requirement

Storybook shows one Button under the standard. The Button stories show every variant, the three text sizes (30, 28, 26 px) and the three icon squares (32, 28, 24 px) by the place each is for (default, a tight group, a row of a list; the header of an artifact, the foot of a preview, over a block), and the states. No story is named after a size that no longer exists, and the tag `inferred` stays only on what the design still does not draw (pressed, the dark theme). The geometry page of the foundations shows the corner tokens at 4 px and the shadows as none. No story of a component shows a button with another corner.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given Storybook, when the Button and IconButton stories are drawn, then no button has a corner over 4 px or a shadow, and the heights are the six of the table.
2. Given the list of stories, then no Button story is named for an inferred or removed size.
3. Given the geometry page, then it reads 4 px for the corners of a button, an input, a small control and a pill.

## Constraints

- Stories are documentation, not tests of markup (AGENTS.md rule 20).
- Story titles `Components/Button` and `Components/IconButton` stay.
- This feature changes corners, shadows, borders of floating pieces and button sizes. It never changes a fill, a background, a text, an action or a label (`ui-two-tone-surfaces` owns the fills).
- Colours and sizes only through the theme contract; no hex, no dark-mode override in a component (ADR 0012). The dark theme gets the same corner and shadow through the tokens.
- The avatar stays round. Pressed, focus and busy stay as `Button` has them today.
- AGENTS.md rule 2: find every caller, consumer, story, fixture and test of what you touch across `packages/ui` and `apps/web` before editing, and name what you checked in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Stories of components changed in epics 02 and 03 beyond keeping them true.
- New components.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (tests guard rules, not today's markup: AGENTS.md rule 20).
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green. `pnpm --filter @helios/ui fidelity -- --all` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code or tells what used to be.
- Nothing committed; the report lists the files touched.
