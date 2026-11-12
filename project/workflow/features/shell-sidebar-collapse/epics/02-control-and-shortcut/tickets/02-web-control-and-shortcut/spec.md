# Ticket 02 · The app: foot control, Ctrl/⌘ B, and nothing else moves the menu

Feature: `shell-sidebar-collapse` · Epic: `02-control-and-shortcut` · Size: M · Depends on: `02-control-and-shortcut/01-ui-foot-control`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 13, 16)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0013-web-app-architecture.md` (one keydown handler in `shortcuts.ts`, the list in `shortcut-list.ts`, key caps from `platform.ts`, stores persisted under `titration.<domain>`)
- `docs/design/modules/00-shell/brief.md`: Walkthrough point 1, Keyboard shortcuts, Decision log row v19
- `apps/web/src/shell/AppSidebar.tsx` and `AppSidebar.test.tsx`, `Shell.tsx`, `shortcuts.ts` and `shortcuts.test.ts`, `shortcut-list.ts` and `shortcut-list.test.tsx`, `platform.ts`
- `apps/web/src/stores/shell.ts` and `shell.test.ts`, `apps/web/src/shell/useRailSidebar.ts`, `RailSidebar.test.tsx`, `apps/web/src/pages/sources/NewSource.tsx`
- `ROADMAP.md`: "How this document is kept", the "Shipped" section "The frame and the Assistant", the "Last updated" line

## Requirement

1. **The control.** The app's sidebar renders `SidebarCollapseButton` from `@helios/ui` at its foot, with the platform's key caps for the shortcut (Ctrl or ⌘, and B). It collapses and expands the menu and the choice keeps being stored as today (`titration.shell` in local storage, `expanded` or `collapsed`).
2. **One place.** The sidebar's edge strip is no longer rendered: the app has no control named "Collapse sidebar" or "Expand sidebar".
3. **The shortcut.** Ctrl/⌘ B switches the menu between its two widths, bound in the shell's single keydown handler. It does nothing, and does not swallow the key, while the focus is in a text field or an editor (there Ctrl/⌘ B keeps whatever it means, bold in the report editor).
4. **The list.** The shortcuts list (`?`) shows "Collapse or expand the menu" with the keys Mod and B in the "Everywhere" group: fifteen shortcuts in three groups.
5. **No page forces the rail.** The mechanism that lets a page force the collapsed menu is removed with its hook, its store state and its tests; New source shows the menu as the person left it.
6. **Roadmap.** `ROADMAP.md` gains one line under "Shipped" › "The frame and the Assistant", in the document's style, saying the left menu collapses to its icons and expands again with one control at its foot or Ctrl/⌘ B, with today's date and `[#100](https://github.com/HeliosSoftware/titration/issues/100)`; the "Last updated" line names this change. The orchestrator replaces the issue link with the pull request once it exists.

## Acceptance

1. With the menu expanded, its foot shows a button named "Collapse menu"; clicking it leaves the menu 76 px wide with a button named "Expand menu" (`aria-expanded="false"`), and local storage `titration.shell` holds `collapsed`.
2. Collapsed, hovering a menu entry shows its name as a tooltip, and hovering the control shows "Expand menu" with the key caps.
3. The collapsed menu survives a reload and navigation to another page; clicking "Expand menu" brings back the 295 px menu.
4. Ctrl/⌘ B outside text fields toggles the menu; with the focus in a text field it changes nothing.
5. `?` lists "Collapse or expand the menu".
6. On New source the menu keeps the width the person chose.
7. No button named "Collapse sidebar" or "Expand sidebar" exists on the page.
8. `ROADMAP.md` has the line and names issue #100.

## Constraints

- `apps/web` only composes library parts: no custom CSS beyond layout utilities, no hand-rolled `<button>`; a wrong look is fixed in `packages/ui` and stated in the report.
- One keydown handler; never a second listener, and never the library provider's `keyboardShortcut` prop.
- Copy: "Collapse menu", "Expand menu", "Collapse or expand the menu". Rule 9 vocabulary.
- The stored key and its values do not change; nothing stored is migrated.
- Remove what becomes unused (rule 13): no dead store field, hook, test or comment about the forced rail.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any behaviour for narrow windows or any automatic collapse (pending row 187).
- The Assistant dock, the topbar, the menu entries and groups.
- The library's `SidebarRail` export itself (it stays in `@helios/ui`).
- `apps/mvp`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; the shortcut tests cover the toggle outside a text field and the no-op inside one.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
