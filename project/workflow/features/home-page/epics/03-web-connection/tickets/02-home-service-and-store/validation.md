# Validation 02 · Home service layer and store

Feature: `home-page` · Epic: `03-web-connection` · Ticket: `02-home-service-and-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from `/home/andres/Helios/titration/.claude/worktrees/home-page`. PowerShell: set each variable with `$env:NAME=value` before its command.

```sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5162/health answers 200 and GET http://localhost:5184 answers 200.

## Preconditions

- Ports 5162 and 5184 are free before Setup. Never stop or touch anything on ports 3000 or 5174.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | GET http://localhost:5184/api/titration/home/attention | 200; `items` of length 4, first `kindLabel` "Needs review" |
| 2 | GET http://localhost:5184/api/titration/home/recent | 200; `items` of length 4 |
| 3 | GET http://localhost:5184/api/titration/home/upcoming | 200; `items` of length 3 |
| 4 | GET http://localhost:5184/api/titration/home/sources | 200; `summary` "all four sources receiving" |
| 5 | GET http://localhost:5184/api/titration/health | 200; `service` is `titration` |
| 6 | Stop the two dev servers; `pnpm --filter @titration/web test` | Exits 0, 0 failed; the output lists tests for the home store |
| 7 | `pnpm --filter @titration/web check` | Exits 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev servers started in Setup (if still running)
```
