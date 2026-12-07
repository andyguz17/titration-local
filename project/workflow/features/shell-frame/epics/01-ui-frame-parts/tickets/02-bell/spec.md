# Ticket 02 · A bell with a count

Feature: `shell-frame` · Epic: `01-ui-frame-parts` · Size: S · Depends on: none

## Read first

- `docs/modules/00-shell/shell-frame/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md` (the fidelity check)
- `docs/design/mockups/conversation-first/project/Tasks.dc.html` and `conversation-first.css` (`.cv-bell` and its count)
- `packages/ui/src/components/topbar/`, `packages/ui/src/icons/` (the `bell` icon exists)

## Requirement

`@helios/ui` gains the bell of the top bar, as `Tasks.dc.html` draws it: a link with the bell icon that sits among the top bar's tools, before the theme toggle, and shows a count when it is given one greater than zero. With no count, or zero, it shows the icon alone. The consumer gives it the destination, the count and its accessible name.

## Acceptance

1. The catalog has a story "Patterns/Topbar › Bell" (`Bell`): the top bar's tools are, in order, the bell showing "2", the theme toggle, the avatar. The bell is a link whose accessible name is "2 to do, opens Tasks".
2. A story "Patterns/Topbar › Bell no count" (`BellNoCount`): the bell shows no number; its accessible name is "Tasks".
3. A count of zero renders the same as no count (covered by a unit test).
4. The bell is reachable with the keyboard and shows the focus ring.
5. Both stories render in the dark theme with the dark tokens.

## Constraints

- The bell is a link, not a button that opens a popover: there is no notifications list (ui skill: no popovers for content).
- The count is shown as given; no cap such as "99+".
- The accessible names above are the story values; the component takes the name from the consumer.
- Tokens only, no hex. The fidelity check of ADR 0012 covers the bell in light and dark.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reading tasks or routing (ticket `03-top-bar-and-bell/02-bell-to-tasks`). Any change in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and the fidelity run for the top bar are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
