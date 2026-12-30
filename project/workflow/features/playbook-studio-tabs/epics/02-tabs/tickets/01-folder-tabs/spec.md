# Ticket 01 · Folder tabs in the library

Feature: `playbook-studio-tabs` · Epic: `02-tabs` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- Boards P5 and P6 and `Studio-More-Open`, `Studio-More-Picked` in `docs/design/mockups/conversation-first/project/`; the last block of `.px-tabs`, `.px-tab` rules in `conversation-first.css` wins over the earlier ones
- `packages/ui/src/components/tabs/tabs.tsx`, `packages/ui/src/components/dropdown-menu/dropdown-menu.tsx`, `packages/ui/src/components/piece-strip/`

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

A component of `@helios/ui` that draws a row of folder tabs joined to the panel under it, for the studio now and the Library later (`library-analyses-by-playbook`). It knows nothing about playbooks.

- Each item has an id, a name, an optional icon and an optional warning mark. One is open.
- It shows four tabs. With five or more items the rest are under a tab that says "N more" with a chevron; it opens a menu with their names. Picking one reports the pick; the open item always has a tab: when it is not among the first four it takes the fourth place and the fourth item goes into the menu. The order given by the caller never changes.
- An optional add tab comes last, with a label and a tooltip from the caller.
- The panel is part of it: the open tab is white and joined to the panel with no line between; the others are grey without a border; 4 px top corners, no shadow; at most 240 px wide, one line, the name cut with an ellipsis and whole in its tooltip.
- Keyboard and roles: a tablist with a label from the caller, arrows between tabs, the menu reachable and closed with Escape.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With four items there is no "N more"; with five it says "1 more"; with seven "3 more".
2. Picking an item of the menu makes it the fourth tab, open, and puts the former fourth in the menu.
3. A tab is never wider than 240 px nor taller than one line.
4. Storybook shows: three items, seven items, the menu open, a picked one, long names, a warning mark, light and dark.

## Constraints

- Colours from the theme only. The `ui` skill says the segmented control is the only tab pattern: add the folder tab to that rule, with when to use which.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Using it in the app (ticket 04).
- Tabs that count (the Library's); leave room for a count only if it costs nothing.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @helios/ui check`, `test`, `build` and `fidelity -- --all` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
