# Ticket 01 · Topbar and theme toggle

Feature: `shell-frame` · Epic: `03-topbar-and-menu` · Size: M · Depends on: `02-navigation/05-rail-persistence`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: topbar, theme; Components: Topbar)
- `docs/design/modules/00-shell/brief.md` "Walkthrough and why" point 3 (topbar 53 px; field left; theme toggle and avatar right; the toggle exists only here)
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` (decision 6: platform key caps; pending row 63)
- `docs/design/mockups/shell/Main.dc.html` (topbar), `docs/design/01-design-system.md` §4.1 (Kbd/AskField)
- `packages/ui/src/screens/shell-shell-dark-rail.screen.tsx` (how `Topbar`, `TopbarTools`, `AskField`, `ThemeToggle`, `TopbarAvatar` compose)
- `packages/ui/src/components/topbar/` (`ThemeToggle` controlled props `value`/`onValueChange`), `packages/ui/src/components/ask-field/`, `packages/ui/src/components/kbd/`
- `apps/web/src/shell/Shell.tsx`, `apps/web/src/stores/theme.ts`, `apps/web/src/stores/session.ts`

## Requirement

The Shell renders the library `Topbar` above the `main` area inside `SidebarInset`: on the left the `AskField` reading "Ask or search" with the key caps for the platform modifier and "K"; on the right `TopbarTools` with `ThemeToggle` and `TopbarAvatar` showing the session user's initials with the user's name as accessible label. `ThemeToggle` is controlled by the theme store (`value` = theme, `onValueChange` = `setTheme`), so clicking it switches the whole frame and the store persists it. A platform helper `shell/platform.ts` exposes `isMac` (from `navigator.platform` or `navigator.userAgentData.platform`), `modKey` (`"⌘"` on macOS, `"Ctrl"` otherwise) and `isModPressed(event)` (`metaKey` on macOS, `ctrlKey` otherwise); it is the single place that decides key caps and modifier handling for the app. Clicking the field sets a `palette` store flag `open` to true (store `stores/palette.ts` with `open`, `mode: "commands" | "shortcuts"`, `openPalette(mode)`, `closePalette()`; nothing renders it until epic 04).

## Acceptance

1. Given the dev server on Windows, when the app opens, then the topbar shows "Ask or search" followed by key caps "Ctrl" and "K"; with a macOS user agent, "⌘" and "K" (the helper is unit-tested for both).
2. Given the topbar, when its height is measured, then it is 53 px (library token).
3. Given the light theme, when the person clicks the theme toggle, then `html` gains `dark`, the sidebar, topbar and centre change colours, and `localStorage["titration.theme"]` holds `dark`; a reload keeps it; clicking again returns to light.
4. Given the topbar, when the avatar is inspected, then it reads "MO" and has an accessible name "Maya Okafor".
5. Given the field, when it is clicked, then the palette store reports `open: true` and `mode: "commands"` (unit test on the store; visually nothing yet).
6. Given `apps/web/src`, when searched, then only `shell/platform.ts` and its test contain the strings "⌘" or "Ctrl".

## Constraints

- Library parts only; the theme toggle exists only in the topbar (design brief point 3); no second toggle anywhere.
- The Ask field is not a text input that keeps text; it opens the palette (epic 04). Do not add a search box.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The user menu (ticket 02), the palette dialog (epic 04), a notifications bell, a sidebar trigger.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
