# Epic 01 · Titration service

Feature: `home-page` · Status: see `state.json`

## Goal

The repository has a third service, `titration`: .NET 10 with clean architecture, recorded in an ADR, answering `GET /health` on port 5162, started by Aspire with the rest of the stack, and reachable by the web app through the address Aspire injects.

## Why this is one testable unit

A person starts the service (alone or under Aspire) and asks `/health`; the ADR is a file they can read. Nothing else depends on Home yet.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/home-page`.

```sh
pnpm install --frozen-lockfile
pnpm --filter @titration/titration dev
```

Open: http://localhost:5162/health. Ready when: it answers 200.

Under Aspire (it binds ports 3000 and 5174, which OviGen holds on this machine; run it only with OviGen stopped):

```sh
cd apphost && aspire run
```

## Scenarios

### S1 · The decision is written

- Given: the branch `feat/home-page`
- When: the person opens `docs/decisions/0014-titration-service.md` and `docs/decisions/README.md`
- Then: ADR 0014 is listed in the index, says the service is .NET 10 with clean architecture, that the contract is OpenAPI with generated web types, and that the service sends tones, not colours; the README no longer lists the contracts question as open; ADR 0004 names `titration` among the services

### S2 · The service answers health

- Given: the service started with `pnpm --filter @titration/titration dev`
- When: the person opens http://localhost:5162/health
- Then: status 200 with a JSON body whose `status` is `ok` and `service` is `titration`

### S3 · Aspire starts it

- Given: OviGen stopped, `cd apphost && aspire run`
- When: the person opens the Aspire dashboard
- Then: a resource named `titration` is listed as Running and healthy, next to `assistant`, `mcp`, `web`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-adr` | S | none | ADR 0014, ADR 0004 amended, decisions index and open question updated |
| `02-service-scaffold` | L | `01-titration-service/01-adr` | `services/ServiceDefaults` and `services/titration` (four projects plus tests) with `/health` |
| `03-aspire-line` | S | `01-titration-service/02-service-scaffold` | `AddProject("titration", ...)`, the web references it, apphost README row |
