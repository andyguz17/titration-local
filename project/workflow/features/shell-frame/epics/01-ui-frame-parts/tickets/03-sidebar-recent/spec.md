# Ticket 03 · The Recent section of the menu

Feature: `shell-frame` · Epic: `01-ui-frame-parts` · Size: S · Depends on: none

## Read first

- `docs/modules/00-shell/shell-frame/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md` (the fidelity check)
- `docs/design/mockups/conversation-first/project/Main.dc.html` and `conversation-first.css` (`.cv-recent`, the label with See all beside it)
- `packages/ui/src/components/sidebar/` (component, `SidebarGroup*`, `SidebarGroupAction`, stories, tests)

## Requirement

The sidebar of `@helios/ui` can draw the Recent section as `Main.dc.html` does: a group label with an action beside it ("See all"), and one-line rows that are cut with an ellipsis. A row can be marked as the current one and can be disabled; the action can be disabled. When the menu is a rail the section is not shown, as `Artifact-Open.dc.html` draws the rail without it.

## Acceptance

1. The catalog has a story "Components/Sidebar › Recent" (`Recent`): under the label "Recent", with "See all" beside it, five rows; the row "Pending tests at discharge by service line and attending" is on one line and cut with an ellipsis; exactly one row is marked current (`aria-current="page"`).
2. A story "Components/Sidebar › Recent disabled" (`RecentDisabled`): the five rows and "See all" are disabled (`aria-disabled="true"` or `disabled`), dimmed, and pressing them does nothing.
3. A story "Components/Sidebar › Recent empty" (`RecentEmpty`): the label "Recent" and "See all" with no rows and no other text.
4. A story "Components/Sidebar › Recent rail" (`RecentRail`): the menu as a rail shows neither the label nor the rows.
5. The stories render in the dark theme with the dark tokens.

## Constraints

- Extend the existing sidebar parts; reuse `SidebarGroupAction` and the menu button's existing disabled look where they fit. No parallel component.
- Tokens only, no hex. The fidelity check of ADR 0012 covers the section in light and dark.
- Vocabulary: "Recent", "See all" (rule 9: a conversation is never a "chat").
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reading conversations (ticket `02-menu/03-recent`). Any change in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and the fidelity run for the sidebar are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
