# Ticket 03 · Theme store

Feature: `shell-frame` · Epic: `01-app-foundation` · Size: S · Depends on: `01-app-foundation/02-test-runner`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: "Light and dark theme"; Contracts: stores)
- `docs/design/01-design-system.md` §9 Themes
- `docs/decisions/0012-helios-ui-component-library.md` (dark mode is `.dark` or `[data-theme="dark"]`)
- `AGENTS.md` (rules 3, 11, 13)
- `apps/mvp/src/lib/store.ts` for how the demo writes a zustand store (shape only; the demo is reference, not production code)
- `apps/web/src/main.tsx`

## Requirement

A zustand store `theme` under `apps/web/src/stores/theme.ts` holds `"light" | "dark"` and persists the choice in `localStorage` under the key `titration.theme`. On the first visit (no stored value) the initial theme is the system preference (`prefers-color-scheme: dark` gives dark, otherwise light). Whenever the theme changes, and once at start-up, the class `dark` is added to or removed from `document.documentElement`. The store exposes `theme`, `setTheme(theme)` and `toggle()`. Nothing in the UI changes the theme yet; the store is wired at start-up and covered by tests. A stored value always wins over the system preference.

## Acceptance

1. Given no stored theme and a browser preferring dark, when the app loads, then `html` has the class `dark`.
2. Given no stored theme and a browser preferring light, when the app loads, then `html` has no class `dark`.
3. Given `localStorage["titration.theme"]` holding a persisted `light` value and a browser preferring dark, when the app loads, then `html` has no class `dark`.
4. Given the store, when `toggle()` is called, then `html` gains or loses `dark` and `localStorage["titration.theme"]` reflects the new value (unit test).
5. Given `apps/web/src/stores/`, when it is listed, then it contains `theme.ts` and its test, and `apps/web/package.json` depends on `zustand` at the version `apps/mvp` uses.

## Constraints

- Store files live in `apps/web/src/stores/`, one per domain, named by the domain (`theme.ts`). Stores never import React components.
- Use zustand's `persist` middleware with the key `titration.theme`; the stored JSON shape is zustand's default.
- Apply the class on `document.documentElement` only; do not set `data-theme`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The theme toggle button (epic 03); any other store.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched (including `pnpm-lock.yaml`).
