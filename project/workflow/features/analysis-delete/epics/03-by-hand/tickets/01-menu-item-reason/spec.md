# Ticket 01 · A disabled menu item says why

Feature: `analysis-delete` · Epic: `03-by-hand` · Size: S · Depends on: `01-design/01-brief-and-artboards`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/README.md`
- `packages/ui/src/components/dropdown-menu/` (component, test, stories) and how `packages/ui/src/index.ts` exports it
- `docs/design/mockups/analysis/Library-Delete-Published.dc.html` and `Library-Delete-Menu.dc.html` (the artboards this draws), `docs/design/mockups/design-system/components/MenuDropdown/`
- `apps/web/src/pages/analyses/RowMenu.tsx` and `BlockActionsMenu.tsx` (today's consumers of the menu)

## Requirement

The dropdown menu of `@helios/ui` can draw what the artboards `Library-Delete-Menu` and `Library-Delete-Published` draw:

- An item in the danger tone (if the library does not have it yet).
- An item that is not available: shown disabled, not clickable, not reachable as an action from the keyboard, with one short line under it that says why (`Deprecate it first.` in the artboard). The reason is read by a screen reader together with the item.

Extend the existing menu exports; do not add a second menu component.

## Acceptance

1. A story of the dropdown menu shows a danger item and a disabled item with the reason "Deprecate it first." under it.
2. A test shows that choosing the disabled item does not call its handler, by pointer or by keyboard, and that the reason is the item's accessible description.
3. The existing menus of the web (`RowMenu`, `BlockActionsMenu`) render as before; their tests pass unchanged.

## Constraints

- Tokens only, no hex; light and dark both follow the tokens (`ui` skill, checks).
- The app composes and the library draws: nothing is styled in `apps/web`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change in `apps/web` (ticket 02).
- The confirmation box: `ConfirmBox` already takes a title, children, `tone`, `busy` and `error`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; `pnpm --filter @titration/web check` still passes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
