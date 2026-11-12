# Epic 03 · One `/health` for the whole stack

Feature: `health-version-and-fixes` · Status: see `state.json`

## Goal

Anyone, including a load balancer or a future status page, asks `GET /health` on the web's address and gets one JSON that says, in the shape HFS uses, whether the stack is up: the titration service's status, version, uptime and timestamps, plus a `services` map with one entry per service (database, hfs, hie, cds, documents, ingest, assistant, mcp), each with its availability and, when it reports one, its version. Every service of the repo also says its own version and uptime in its own `/health`. Outside a release the version reads `dev` (issue #126, second half).

## Why this is one testable unit

Everything is observed with `curl` against the slot's ports and the web's address. A person compares the JSON keys and values with the expected ones.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py health-version-and-fixes up
```

Open: http://localhost:5274/health. Ready when: it answers 200 with `"service":"titration"`.

## Scenarios

### S1 · Each service names its version

- Given: the stack of slot 1 is up
- When: the person calls `curl -s http://localhost:5262/health` (titration), `:5263/health` (ingest), `:5260/health` (mcp) and `:3100/health` (assistant)
- Then: each answers 200 with `"version":"dev"`, a numeric `uptime_seconds` that grows between two calls, an ISO 8601 `started_at` and a `timestamp` close to now

### S2 · Titration aggregates the stack

- Given: the stack of slot 1 is up with the Assistant enabled
- When: the person calls `curl -s http://localhost:5262/health`
- Then: `status` is `ok`, `service` is `titration`, and `services` has exactly the keys `database`, `hfs`, `hie`, `cds`, `documents`, `ingest`, `assistant`, `mcp`; every `status` is `ready`; `services.hfs.version` is the HFS release the stack runs (`0.2.5` today), `services.ingest.version`, `services.assistant.version` and `services.mcp.version` are `dev`; `runs` is still present

### S3 · The public address forwards to it

- Given: the same stack
- When: the person calls `curl -s http://localhost:5274/health` (the web's address)
- Then: the same JSON as S2 (service `titration`, `services` map), content type JSON, status 200

### S4 · A missing service makes it degraded, not broken

- Given: the unit tests of titration's health
- When: the suite runs
- Then: the test that simulates an unreachable ingest passes: `status` is `degraded`, `services.ingest.status` is `unavailable`, every other entry is reported, the answer is still HTTP 200

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-dotnet-health-version` | M | none | titration, ingest and mcp add `version`, `uptime_seconds`, `started_at`, `timestamp`; version from `TITRATION_VERSION`, default `dev`; Dockerfiles set it from the build argument |
| `02-assistant-health-version` | S | none | The same four fields in the Assistant service's `/health` |
| `03-aggregate-health` | L | 01, 02 | titration probes every service in parallel with a short timeout and answers `services` and `status` ok/degraded; apphost and compose give it the URLs; README contract |
| `04-public-health-route` | S | 03 | Caddy and the dev proxy forward `/health` to titration; the web container's own check moves to `/` |
