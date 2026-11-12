# Epic 01 · App foundation

Feature: `shell-frame` · Status: see `state.json`

## Goal

The web application stops being a placeholder card and starts drawing from the shared component library with the Helios theme and the design fonts. The theme follows the system on the first visit and is remembered afterwards. The app has a test runner, so the repo-wide `pnpm test` covers it. Nothing of the Shell is visible yet; the centre shows one library-drawn page head.

## Why this is one testable unit

A person opens the app and sees a library-drawn page in the Figtree font with the Helios colours, light or dark according to their system, and sees `pnpm test` run web tests. No knowledge of the code is needed: a browser and two terminal commands.

## Start

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev
```

Open: http://localhost:5174. Ready when: the page shows the title "Titration" in a page head, not a card.

## Scenarios

### S1 · The library draws the page

- Given: the dev server is running
- When: the person opens http://localhost:5174
- Then: the page shows a page head titled "Titration" rendered in Figtree; the background and text use the Helios theme colours (no browser defaults, no white card with a shadow); the browser console shows no theme warning

### S2 · The theme follows the system and is remembered

- Given: the browser is set to prefer a dark colour scheme and the site's storage is empty
- When: the person opens the app
- Then: the page is dark (the `html` element has the class `dark`); after the stored theme is set to light and the page reloaded, the page is light although the system still prefers dark

### S3 · Tests cover the app

- Given: a clean install
- When: the person runs `pnpm test` at the repository root
- Then: the output lists `@titration/web` with at least one passing test file and ends green

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-library-consumer` | M | none | `apps/web` depends on `@helios/ui`, imports the styles in order, owns a theme copy, loads the fonts, renders one `PageHead` |
| `02-test-runner` | S | `01-library-consumer` | Vitest with testing-library and jsdom in `apps/web`, a `test` script, one smoke test |
| `03-theme-store` | S | `02-test-runner` | Zustand `theme` store: system on first visit, persisted, applies the `dark` class to `html` |
