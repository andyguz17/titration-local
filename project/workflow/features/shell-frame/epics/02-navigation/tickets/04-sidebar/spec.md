# Ticket 04 · Sidebar

Feature: `shell-frame` · Epic: `02-navigation` · Size: M · Depends on: `02-navigation/02-page-landings`, `02-navigation/03-session-config`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: sidebar; Components: Sidebar parts, `Brand`, icons)
- `docs/design/modules/00-shell/brief.md` "Walkthrough and why" points 1 and 2, "Patterns fixed here for every module" (section labels styled differently from items)
- `docs/design/05-pending.md` rows 48, 55, 59
- `docs/design/mockups/shell/Main.dc.html` (light frame: brand, organization, groups, icons, current entry) and `docs/design/mockups/shell/build_shell.py` (the icon per entry)
- `packages/ui/src/screens/shell-shell-dark-rail.screen.tsx` (reference composition of the sidebar from library parts)
- `packages/ui/src/components/sidebar/sidebar.tsx` (`SidebarMenuButton` `render` and `isActive`, `SidebarGroupLabel`, `SidebarRail`)
- `packages/ui/src/components/brand/` (`Brand`, `BrandLogo`, `BrandText`, `BrandName`, `BrandOrganization`)
- `.agents/skills/ui/SKILL.md`, `AGENTS.md` (rules 9, 10)
- `apps/web/src/shell/Shell.tsx`, `apps/web/src/shell/entries.ts`, `apps/web/src/stores/session.ts`

## Requirement

The Shell's sidebar slot renders the library sidebar from the entries table and the session store. The header is `Brand` (orb, "Titration", and `BrandOrganization` with the organization name as plain text; no chevron, no `BrandOrganizationButton`, no menu); the brand links to Home through `AppLink`. The content is four `SidebarGroup`s in the order Work, Data, Explore, Manage, each with a `SidebarGroupLabel` and a `SidebarMenu` of `SidebarMenuItem`/`SidebarMenuButton` rows, one per entry of that group, in array order, with the entry's icon and label. Each button renders as the shell link (`render` prop) to `href(id)`, with `isActive` true for the entry whose path matches the current location (Home only on `/`); `tooltip` is the label (shown by the library in the rail). `SidebarRail` is present for ticket 05. The reference screen in `packages/ui/src/screens/shell-shell-dark-rail.screen.tsx` is the composition to follow; icons are the ones that screen and `build_shell.py` name for each entry, from `@helios/ui/icons`.

## Acceptance

1. Given the dev server, when the person opens `/`, then the sidebar shows, top to bottom: the orb, "Titration", "Northgate Health"; then the labels Work, Data, Explore, Manage with their entries in the order of pending row 48; no chevron or button next to the organization name.
2. Given the sidebar, when its DOM is inspected, then the group labels and the entries use different library classes (labels are not menu buttons) and every entry row has an `svg` icon and a text label.
3. Given the person is on `/`, when they click "Sources", then the URL becomes `/data/sources`, the Sources row has `aria-current="page"` and the Home row does not.
4. Given `/explore/sql-queries` opened directly, when the sidebar renders, then "FHIR SQL queries" has `aria-current="page"` and no other row does.
5. Given `/nowhere`, when the sidebar renders, then no row has `aria-current="page"`.
6. Given the sidebar, when its width is measured, then it is 295 px (the library token).
7. Given `apps/web/src`, when searched, then "Mappings" and "tenant" appear nowhere, and no `<nav`, `<aside`, `<ul` or `<button` element is hand-written in `shell/` (the library parts render them).

## Constraints

- Composition only: library parts, library tokens, no custom CSS beyond layout utilities the reference screen already uses; a gap is fixed in `packages/ui`, never restyled in the app (ui skill). If a part is missing, stop and report it instead of hand-rolling markup.
- The active state comes from the router's location, derived in the shell, not from component state.
- The sidebar's open state stays uncontrolled in this ticket (`defaultOpen`), persisted by ticket 05.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rail persistence (ticket 05), the topbar (epic 03), badges or counts on entries, the organization menu, hiding sections by role.

## Definition of done

- Tests for the new behaviour pass (a render test asserting the four labels, the twelve entries in order and the active row for a given location) and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
