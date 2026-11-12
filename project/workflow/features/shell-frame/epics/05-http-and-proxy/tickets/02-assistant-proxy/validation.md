# Validation 02 · Assistant proxy

Feature: `shell-frame` · Epic: `05-http-and-proxy` · Ticket: `02-assistant-proxy`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web build
PORT=3010 pnpm --filter @titration/assistant dev
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

PowerShell: set each variable with `$env:NAME=value` before its command.

Ready when: GET http://localhost:3010/health answers 200 and GET http://localhost:5184 answers 200.

## Preconditions

- Ports 3010 and 5184 free before Setup (ports 3000 and 5174 belong to other apps on this machine: never stop or touch them); port 3999 has nothing listening.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w "%{http_code}" http://localhost:5184/api/assistant/health` | `200` |
| 2 | `curl -s http://localhost:5184/api/assistant/health` and `curl -s http://localhost:3010/health` | Identical bodies |
| 3 | Stop the web dev server; start it again with the variable set: `services__assistant__http__0=http://localhost:3999 pnpm --filter @titration/web dev --port 5184 --strictPort` (PowerShell: `$env:services__assistant__http__0='http://localhost:3999'; pnpm --filter @titration/web dev --port 5184 --strictPort`); wait until GET http://localhost:5184 answers 200 | — |
| 4 | `curl -s -o /dev/null -w "%{http_code}" http://localhost:5184/api/assistant/health` | A code in 500–599 |
| 5 | Stop the web dev server; start it again exactly as in Setup (variable http://localhost:3010); then `grep -c "http://localhost:3000" apps/web/vite.config.ts` | GET http://localhost:5184/api/assistant/health answers `200`; grep prints 1 or more (the default when the variable is absent) |
| 6 | `grep -rlE "localhost:3000|services__assistant|VITE_" apps/web/dist` | No output |
| 7 | `grep -c "api/assistant" apps/web/README.md; grep -c "services__assistant__http__0" apps/web/README.md; grep -c "localhost:3000" apps/web/README.md` | Three numbers, each 1 or more |
| 8 | `grep -n "envPrefix" apps/web/vite.config.ts; grep -n -A3 "define" apps/web/vite.config.ts | grep -iE "assistant|url|services__|localhost"` | No output (a `define` for the app version is allowed; none for service URLs) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the web dev server and the assistant service started in Setup
```
