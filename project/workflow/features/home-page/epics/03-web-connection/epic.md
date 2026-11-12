# Epic 03 · Web connection

Feature: `home-page` · Status: see `state.json`

## Goal

The web app reads Home from `titration`: its types come from the service's OpenAPI document, its requests go through `/api/titration`, and the Home head shows the greeting and the data line built from the service's answer, with a link to Data › Sources.

## Why this is one testable unit

A person opens the Home page and sees the data line the service sent; stopping the service turns it into a notice with Retry. A build from a clean checkout proves the type generation.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/home-page`, each server in its own terminal (PowerShell: set each variable with `$env:NAME=value` before its command).

```sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184/. Ready when: the page shows "Good morning", "Good afternoon" or "Good evening" with "Maya".

## Scenarios

### S1 · The head reads from the service

- Given: both servers running
- When: the person opens http://localhost:5184/
- Then: under the greeting one line reads today's date (for example "Monday 20 October 2026"), "Data as of 04:12 today, all four sources receiving" and a "Sources" link

### S2 · The link goes to Sources

- Given: S1
- When: the person chooses "Sources" on the data line
- Then: the Sources page opens at `/data/sources` and Sources is marked in the sidebar

### S3 · The service is down

- Given: the web running, `titration` stopped
- When: the person opens http://localhost:5184/
- Then: the greeting stays; the data line reads "Could not load the data line." with a Retry button; starting the service and choosing Retry shows the data line without reloading the page

### S4 · The contract guards the web

- Given: a clean checkout of the branch
- When: the person runs `pnpm build` and `pnpm check` at the root
- Then: both exit 0, and `git status` shows no generated file

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-generated-types` | L | `02-home-reads/03-openapi-document` | The web generates its types from the service's document on every dev, check, test and build |
| `02-home-service-and-store` | M | `03-web-connection/01-generated-types` | `/api/titration` proxy, `services/home`, `home` store with per-section status |
| `03-page-head` | S | `03-web-connection/02-home-service-and-store` | Greeting and data line with link, loading and error with Retry |
