# Ticket 02 · User menu

Feature: `shell-frame` · Epic: `03-topbar-and-menu` · Size: M · Depends on: `03-topbar-and-menu/01-topbar-and-theme-toggle`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: user menu; Scenario S6)
- `docs/design/modules/00-shell/brief.md` "Walkthrough and why" points 9 and 10 (flat menus; user menu items)
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` (decision 4: Sign out present and disabled; pending row 62)
- `docs/design/mockups/shell/Menus.dc.html` (the drawn user menu)
- `docs/design/01-design-system.md` §4.1 (MenuDropdown) and §8 copy
- `packages/ui/src/components/dropdown-menu/` (`DropdownMenu`, `Trigger`, `Content`, `Header`, `Item`, `Separator`, `Footer`, disabled items), `packages/ui/src/components/kbd/`
- `apps/web/src/shell/Shell.tsx` (topbar), `apps/web/src/stores/session.ts`, `apps/web/src/stores/palette.ts`

## Requirement

The avatar is the trigger of a flat library `DropdownMenu` (no nested menus, no submenus). Top to bottom, as `Menus.dc.html` draws it: a header with the user's name and email; a "Your access" section rendered as plain text lines from the session store (Roles, Provider names, Assistant works on); an item "Keyboard shortcuts" with a `Kbd` "?" that opens the palette in shortcuts mode (`openPalette("shortcuts")`); an item "Sign out" in the disabled state (not focusable for activation, visibly dimmed), with no handler; and the version line from the session store ("Titration v0.1.0 · Helios FHIR Server") as the last, non-interactive line. Escape closes the menu and returns focus to the avatar. Nothing in the menu switches organization, theme or role.

## Acceptance

1. Given the app, when the person clicks the avatar, then a menu opens with, in order: "Maya Okafor", "maya.okafor@northgate.example", "Your access", "Roles: Analyst, Clinical reviewer", "Provider names: Hidden", "Assistant works on: De-identified sample", "Keyboard shortcuts" with a "?" key cap, "Sign out", "Titration v0.1.0 · Helios FHIR Server".
2. Given the open menu, when "Sign out" is inspected, then it has `aria-disabled="true"` (or the `disabled` attribute) and clicking it changes nothing (the menu stays, no navigation, no storage change).
3. Given the open menu, when "Keyboard shortcuts" is activated, then the palette store reports `open: true, mode: "shortcuts"` and the menu closes (unit test on the store; the dialog arrives in epic 04).
4. Given the open menu, when Escape is pressed, then the menu closes and focus is on the avatar.
5. Given the open menu, when its items are listed, then none mentions organization, theme, role, or tenant; the version line is the last child and is not a menu item.

## Constraints

- Flat menu: one level, library parts only (design brief point 9, UX rules: no nested menus).
- Texts from the session store, never literals in the component; the version line is derived there.
- Vocabulary: "Your access", "Keyboard shortcuts", "Sign out" exactly; Assistant with a capital A (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any sign-out behaviour, profile page, organization switching, role switching; the shortcuts dialog itself (epic 04).

## Definition of done

- Tests for the new behaviour pass (render test: order of lines, disabled Sign out, store call on Keyboard shortcuts) and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
