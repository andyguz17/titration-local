# Ticket 01 · Library consumer

Feature: `shell-frame` · Epic: `01-app-foundation` · Size: M · Depends on: none

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope, Components, Contracts)
- `AGENTS.md` (rules 1, 2, 3, 8, 10, 13, 15)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/README.md` (consumer setup: CSS order, theme copy, dark mode, fonts, `checkTheme`)
- `docs/decisions/0012-helios-ui-component-library.md`
- `packages/ui/package.json` (exports), `packages/ui/scripts/copy-styles.mjs`
- `apps/web/` as it is today: `package.json`, `vite.config.ts`, `index.html`, `src/main.tsx`, `src/App.tsx`, `src/index.css`
- `apps/mvp/index.html` for how the demo loads fonts, if it does

## Requirement

`apps/web` becomes a consumer of `@helios/ui`. The app depends on the library as a workspace dependency, its stylesheet imports Tailwind, the library styles and the app-owned copy of the Helios theme in that order, the app loads the design fonts (Figtree for body, IBM Plex Mono for code), and `main.tsx` calls `checkTheme()` in development. The placeholder card is replaced by one `PageHead` whose title is "Titration" and nothing else. The library builds before the app (Turborepo `^build` already orders it). No hex colour appears in `apps/web/src`.

## Acceptance

1. Given a clean install, when `pnpm --filter @titration/web build` runs, then it ends green and the built CSS contains the library's component classes and the Helios theme variables.
2. Given the dev server, when the person opens http://localhost:5174, then the page shows a `PageHead` titled "Titration" rendered with the Figtree font family and the Helios background and text colours; no card, no shadow.
3. Given the dev server, when the person opens the browser console, then no warning about missing theme variables appears.
4. Given `apps/web/src`, when it is searched for a hex colour (`#` followed by three or six hex digits), then nothing matches.
5. Given `apps/web/src/index.css` (or the stylesheet `main.tsx` imports), when it is read, then the first three imports are, in order, Tailwind, `@helios/ui/styles.css` and the app's own theme file, and that theme file is a copy of `@helios/ui/themes/helios.css`, not an import of it.

## Constraints

- The theme is copied, not imported (ADR 0012). Name the copy `apps/web/src/theme.css` and note in a one-line comment at its top which library version it was copied from.
- Fonts load from `index.html` the way `packages/ui/README.md` or `docs/design/01-design-system.md` §9 prescribe; if neither prescribes a source, use the same mechanism the demo uses.
- Dark mode is the `dark` class on `html` (ADR 0012). Do not add a theme switch in this ticket.
- The only visible element is the `PageHead`; do not start the sidebar or the topbar.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The theme store and toggle (ticket 03), the test runner (ticket 02), the router, the Shell layout.
- Changing anything in `packages/ui`.

## Definition of done

- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web build` are green; `pnpm --filter @helios/ui build` was run first.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
