# Ticket 05 · Rail persistence

Feature: `shell-frame` · Epic: `02-navigation` · Size: S · Depends on: `02-navigation/04-sidebar`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: "the rail at 76 px with icons only ... the sidebar state kept across reloads"; Contracts: `shell` store persisted)
- `docs/design/modules/00-shell/brief.md` "Walkthrough and why" point 2 (rail 76 px)
- `docs/design/mockups/shell/Shell-Dark-Rail.dc.html`
- `packages/ui/src/components/sidebar/sidebar.tsx` (`SidebarProvider` `open`/`onOpenChange`, "No cookie: persist the state from onOpenChange", `collapsible="icon"`, `SidebarRail`, `keyboardShortcut` opt-in)
- `apps/web/src/stores/theme.ts` (persist pattern), `apps/web/src/shell/Shell.tsx`

## Requirement

A zustand store `shell` under `apps/web/src/stores/shell.ts` holds `sidebar: "expanded" | "collapsed"` (default expanded), persisted in `localStorage` under `titration.shell`, with `setSidebar(state)` and `toggleSidebar()`. `SidebarProvider` becomes controlled: `open` from the store, `onOpenChange` writing it. The library's `SidebarRail` (already present) and the collapsed state produce the 76 px rail with icons only and the labels as tooltips. The library's keyboard shortcut for the sidebar stays off (not passed), because Ctrl/⌘B is bold in the report editor.

## Acceptance

1. Given the expanded sidebar, when the person activates the rail edge (`SidebarRail`), then the sidebar is 76 px wide, shows only icons (no entry label is visible) and `localStorage["titration.shell"]` contains `"sidebar":"collapsed"`.
2. Given the collapsed state stored, when the page reloads, then the rail is shown at 76 px from the first paint.
3. Given the rail, when the person activates the rail edge again, then the sidebar is 295 px, labels visible, and the stored value is `expanded`.
4. Given the page, when the person presses Ctrl+B (or ⌘B), then the sidebar state does not change.
5. Given the store, when `toggleSidebar()` runs twice in a test, then the state returns to its initial value and the persisted value follows each change (unit test).

## Constraints

- Persist with the same middleware and key style as the theme store (`titration.<domain>`).
- No custom width: the library tokens `--sidebar-width` (295 px) and `--rail-width` (76 px) decide.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A sidebar trigger in the topbar (not drawn); mobile layout (the library has no sheet).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
