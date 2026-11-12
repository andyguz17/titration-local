# Epic 02 · Navigation

Feature: `shell-frame` · Status: see `state.json`

## Goal

The app has the Shell as its frame: a sidebar with the brand, the organization name and the four groups (Work, Data, Explore, Manage) with their entries, and a centre that changes with the URL. Each entry lands on its module's page head and nothing else; Home greets by time of day. Collapsing the sidebar leaves a rail of icons, and both the current page and the rail state survive a reload. The topbar is not there yet.

## Why this is one testable unit

A person opens the app, clicks every entry, watches the URL and the page head change, reloads, collapses the sidebar and reloads again. Everything is observable in the browser.

## Start

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev
```

Open: http://localhost:5174. Ready when: the sidebar with "Titration" and "Northgate Health" is visible.

## Scenarios

### S1 · The frame draws from the library

- Given: the dev server is running
- When: the person opens http://localhost:5174
- Then: the sidebar shows the orb, "Titration" and "Northgate Health" as plain text (no chevron, no menu), then the groups Work (Home, Analyses, Reports, CDS Hooks, Tasks), Data (Sources, Transforms, Monitoring), Explore (View definitions, FHIR SQL queries, FHIR SQL views), Manage (Admin), in that order, group labels styled as labels (smaller, muted) and entries as rows with icons; the centre shows "Good morning, Maya" (or afternoon / evening by the hour); "Mappings" appears nowhere

### S2 · Only the centre changes

- Given: the person is on Home
- When: they click Sources
- Then: the centre shows the page head "Sources", the Sources entry is marked as current, the URL is `/data/sources`, and a reload lands on Sources with the entry still marked

### S3 · Every entry lands

- Given: the person is on Home
- When: they click each of the other eleven entries in turn
- Then: each shows its own page head with the entry's label as title (Analyses, Reports, CDS Hooks, Tasks, Sources, Transforms, Monitoring, View definitions, FHIR SQL queries, FHIR SQL views, Admin) and an empty body below it

### S4 · Rail survives a reload

- Given: the sidebar is expanded
- When: the person collapses it with the rail edge and reloads
- Then: the sidebar is a 76 px rail of icons with no labels, and stays so after the reload; expanding it again shows the 295 px sidebar

### S5 · Unknown path

- Given: the dev server is running
- When: the person opens http://localhost:5174/nowhere
- Then: the frame is drawn, the centre is empty and no entry is marked

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-route-table` | M | `01-app-foundation/03-theme-store` | Typed entries table, `href()`, react-router data mode with the Shell layout, root to Home, empty centre for unknown paths, boundary tests |
| `02-page-landings` | M | `01-route-table` | Twelve page folders exporting routes with their `PageHead`; Home greets by hour |
| `03-session-config` | S | `01-route-table` | App configuration file and `session` store: organization, user, access lines, version |
| `04-sidebar` | M | `02-page-landings`, `03-session-config` | Library sidebar fed by the entries table; brand with organization; current entry marked |
| `05-rail-persistence` | S | `04-sidebar` | `shell` store persisted; rail at 76 px; state survives a reload |
