# Epic 06 · Decisions and rules

Feature: `shell-frame` · Status: see `state.json`

## Goal

What this feature built becomes the written rule for every later page: an ADR fixes the `apps/web` architecture (layers, router and URL strategy, state library, HTTP client, service proxy, shortcuts policy, platform key caps), the app README describes the layers and how to run and test the app, and the ui skill tells any agent how to consume the library and compose a page from its parts, with a check that catches hand-rolled markup.

## Why this is one testable unit

A person opens three files and checks they say what the feature does; the pre-push gate runs green at the root. No code reading is required beyond grepping for the sections named here.

## Start

```sh
pnpm install --frozen-lockfile
```

Open: `docs/decisions/0013-web-app-architecture.md`, `apps/web/README.md`, `.agents/skills/ui/SKILL.md`. Ready when: the three files exist.

## Scenarios

### S1 · The ADR fixes the architecture

- Given: `docs/decisions/`
- When: the person opens the ADR 0013 and the folder's README
- Then: the ADR, in the template's sections, decides the layers (pages, shell, stores, services, services/http), react-router 7 data mode with clean paths and the shell-owned typed route table, zustand, the fetch wrapper with interceptors and the normalized error, the `/api/assistant` proxy, the shortcuts policy (full drawn list, bind what works) and the platform key caps; it names when to reopen the router decision; the README index has its row

### S2 · The app README tells the truth

- Given: `apps/web/README.md`
- When: the person reads it
- Then: it describes each folder under `src/` in one line, the three rules (pages never call HTTP, services never import React, only the shell imports the router), the scripts `dev`, `check`, `test`, `build`, the port, the proxy and its environment variable, the theme copy, and the stores and their storage keys

### S3 · The ui skill guides a consumer

- Given: `.agents/skills/ui/SKILL.md`
- When: the person reads it
- Then: it has a "Consumer setup" section (dependency, CSS order, theme copy, fonts, `dark` class, `checkTheme`), a "Composition" section (app composition in `apps/web`, parts in the library, the reference screen, a gap is fixed in the library), and under "Checks" a grep against hand-rolled markup in `apps/web/src` next to the hex grep

### S4 · The gate is green

- Given: a clean install at the root
- When: the person runs `pnpm check`, `pnpm test` and `pnpm build`
- Then: all three end green and the test output includes `@titration/web`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-adr-web-architecture` | S | `04-palette/03-shortcuts-mode-and-sequences`, `05-http-and-proxy/02-assistant-proxy` | ADR 0013 from the template, index row in `docs/decisions/README.md` |
| `02-app-readme` | S | `01-adr-web-architecture` | `apps/web/README.md` rewritten for the real app |
| `03-ui-skill-consumer` | S | `01-adr-web-architecture` | ui skill: Consumer setup, Composition, markup check |
