# Validation 02 · Service scaffold

Feature: `home-page` · Epic: `01-titration-service` · Ticket: `02-service-scaffold`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from `/home/andres/Helios/titration/.claude/worktrees/home-page`.

```sh
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
```

The dev server is started in step 3, after `check` and `test`: on Windows a running server locks the build output and makes them fail.

## Preconditions

- Port 5162 is free before Setup. Never stop or touch anything on ports 3000 or 5174.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/titration check` | Exits 0 |
| 2 | `pnpm --filter @titration/titration test` | Exits 0; output reports passed tests and 0 failed |
| 3 | Start `pnpm --filter @titration/titration dev` in the background; wait until GET http://localhost:5162/health answers 200 (up to 60 s) | Server is up |
| 4 | GET http://localhost:5162/health | 200; JSON body has `status` = `ok` and `service` = `titration` |
| 5 | GET http://localhost:5162/health with header `x-correlation-id: check-123` | 200; response header `x-correlation-id` is `check-123` |
| 6 | GET http://localhost:5162/nothing-here | 404 |
| 7 | Look at the dev server's console output after steps 4 to 6 | One log line per request with the path, the status and the correlation id; no request body |
| 8 | List `services/titration/` and `services/ServiceDefaults/` | `services/titration` has `README.md`, `package.json`, and folders or projects named `Titration.Domain`, `Titration.Application`, `Titration.Infrastructure`, `Titration.Api`, `Titration.Tests`; `services/ServiceDefaults` has a `README.md` |
| 9 | Read `services/titration/README.md` | Names port 5162, the run and test commands, and ADR 0014 |
| 10 | Stop the dev server; run `pnpm check` at the root | Exits 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in step 3, if still running
```
