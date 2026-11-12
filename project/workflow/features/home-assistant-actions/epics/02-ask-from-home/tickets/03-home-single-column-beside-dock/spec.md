# Ticket 03 · Home in one column beside the panel

Feature: `home-assistant-actions` · Epic: `02-ask-from-home` · Size: S · Depends on: none

## Read first

- `docs/modules/01-home/home-assistant-actions/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/home-assistant-actions/brief.md` (decisions that replace its stale parts)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/section/section.tsx` (`MarginLayout`: fixed grid `minmax(0,1fr) var(--aside-width)`; `MarginAside`: sticky, left border)
- `packages/ui/src/themes/helios.css` (`--aside-width` 300px, `--assistant-width` 460px, wide 640px), `apps/web/src/pages/home/HomeLanding.tsx`, `apps/web/src/shell/AssistantDock.tsx`
- The Home Ask artboards added on this branch (`docs/design/mockups/home/Home-Ask-*.dc.html`): one column beside the panel

## Requirement

`MarginLayout` responds to its own width, not to the window: when the layout is narrower than 880px the margin sits under the main column, full width, with no left border and not sticky, 40px below it; at 880px or wider it is the two-column layout of today. So Home keeps its rows readable when the Assistant panel is open, in both panel widths, and returns to two columns when it closes.

## Acceptance

Observable statements; the validator checks them from the outside.

1. At a 1440px window with the panel closed, "Pick up where you left off" is to the right of Needs you.
2. With the panel open at the same window, "Pick up where you left off" starts below the end of Needs you and spans the same width.
3. With the panel open, every Needs you row keeps its kind tag, title, time and button on one line group with no text overlapping a button.
4. Closing the panel restores the two columns without a reload.

## Constraints

- A container query on the layout (or the equivalent already used in `@helios/ui`); no JavaScript measuring.
- The change applies wherever `MarginLayout` is used; list those pages in the report.
- Story or fixture for the narrow state, as the component folder does for its other states.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Plan, source (never feed), Organization.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing the panel widths or the sidebar.
- Phone layouts.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter ./packages/ui check`, `pnpm --filter ./packages/ui test` and `pnpm --filter @titration/web check` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
