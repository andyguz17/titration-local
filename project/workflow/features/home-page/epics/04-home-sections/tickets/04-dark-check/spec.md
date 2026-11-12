# Ticket 04 · Dark theme check

Feature: `home-page` · Epic: `04-home-sections` · Size: S · Depends on: `04-home-sections/03-loading-and-errors`

## Read first

- `docs/modules/01-home/home-page/brief.md` ("States": Dark)
- `docs/design/mockups/home/Home-Dark.dc.html` (H4), `packages/ui/src/screens/home-home-dark.screen.tsx`
- `docs/design/05-pending.md` row 59 (sidebar differences are expected)
- `.agents/skills/ui/SKILL.md` (light and dark must match the artboard; no hex)
- `apps/web/src/pages/home/`

## Requirement

The finished Home page reads correctly under the dark theme from the Shell's toggle, as H4 draws it: same layout and texts; chips, badges, warning and danger weights, the Assistant mark, skeletons and error notices all use theme tokens and stay legible. Fix any deviation in the page composition or, if the cause is a library part, in `packages/ui` with its test. Add a test that renders the Home page under the `dark` class and finds every section.

## Acceptance

1. With both servers running, switching to dark shows the same page as H4 (except the pass-1 sidebar, pending row 59).
2. With the service stopped, the notices and Retry buttons are legible in dark.
3. Switching back to light shows H1 unchanged.
4. `pnpm --filter @titration/web check` and `test` exit 0.

## Constraints

- No hex and no theme-specific classes in `apps/web/src`; tokens only.

## Out of scope

- New states, new copy, the sidebar.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
