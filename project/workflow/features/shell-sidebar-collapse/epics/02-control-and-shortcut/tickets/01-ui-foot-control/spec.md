# Ticket 01 · `SidebarCollapseButton` in `@helios/ui`

Feature: `shell-sidebar-collapse` · Epic: `02-control-and-shortcut` · Size: M · Depends on: `01-design/01-brief-and-artboards`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/00-shell/brief.md`: Walkthrough point 1 and the Decision log row v19 (written by ticket `01-design/01-brief-and-artboards`)
- The artboards `docs/design/mockups/shell/Main.dc.html`, `Shell-Dark.dc.html`, `Shell-Rail.dc.html`, `Shell-Dark-Rail.dc.html` (the sidebar's foot)
- `packages/ui/src/components/sidebar/sidebar.tsx` (`SidebarFooter`, `SidebarSeparator`, `SidebarMenuButton` and its rail tooltip, `SidebarTrigger`, `SidebarRail`, `useSidebar`), `sidebar.stories.tsx`, `sidebar.test.tsx`, `sidebar.fixture.tsx`
- `packages/ui/src/components/primitives/tooltip.tsx`, the `Kbd` component, `PanelLeftIcon` in `packages/ui/src/icons/`
- `packages/ui/src/screens/` (the Shell screens, among them `shell-shell-dark-rail.screen.tsx`)

## Requirement

The Sidebar family gains one part, exported from `@helios/ui` as `SidebarCollapseButton`, that a sidebar places in its `SidebarFooter` and that draws the foot control of the Shell artboards:

- Expanded: a hairline, then one quiet row with the panel icon and the text "Collapse menu". Its accessible name is "Collapse menu" and it says it is expanded (`aria-expanded="true"`).
- Collapsed (rail): the same hairline, then the panel icon alone in the rail's 48 px square. Its accessible name is "Expand menu", `aria-expanded="false"`, and on hover or keyboard focus a tooltip to its right says "Expand menu" followed by the key caps when the part is given a shortcut.
- Activating it (click, Enter, Space) switches the sidebar between the two widths through the provider, so a controlled provider gets `onOpenChange`.
- It takes an optional `shortcut` (the key caps to show, for example `["Ctrl", "B"]`); the part shows them, it does not bind any key.
- It is reachable by keyboard and shows the token focus ring.

Stories: the control expanded and collapsed, in the Sidebar stories, light and dark as the other stories do. The Shell reference screens in `packages/ui/src/screens/` that draw the sidebar gain the control so they match their artboards.

Tests in `sidebar.test.tsx`, with exactly these titles so the validation can find them:

- `collapse button: says Collapse menu when expanded and collapses on click`
- `collapse button: says Expand menu in the rail and expands on click`
- `collapse button: shows its name and the shortcut as a tooltip only in the rail`
- `collapse button: reports the change to a controlled provider`

## Acceptance

1. `pnpm --filter @helios/ui test` passes, and its verbose output lists the four test titles above as passed.
2. `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui build` pass; the built type declarations export `SidebarCollapseButton`.
3. The fidelity check of the Shell screens passes (`pnpm --filter @helios/ui fidelity -- --all`), or the report says which screens it does not cover and why.

## Constraints

- Tokens only, no hex; no new dependency; compose the existing parts (`SidebarSeparator`, the tooltip primitive, `Kbd`, `PanelLeftIcon`) rather than restyling.
- Copy is exactly "Collapse menu" and "Expand menu"; sentence case.
- `SidebarRail`, `SidebarTrigger` and the provider's opt-in `keyboardShortcut` stay in the library as they are; this ticket adds a part, it does not change existing ones.
- No tooltip while expanded: the name is already in view.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `apps/web` (ticket 02): rendering the control in the app, the shortcut, removing the edge strip.
- Any change to the sidebar's widths, the brand or the menu buttons.
- The mockups and the design documents (epic 01).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
