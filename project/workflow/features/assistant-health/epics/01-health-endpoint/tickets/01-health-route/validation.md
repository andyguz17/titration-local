# Validation 01 · Health route

Feature: `assistant-health` · Epic: `01-health-endpoint` · Ticket: `01-health-route`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in the background from the repository root:

```sh
pnpm --filter @titration/assistant dev
```

Ready when: `curl -s -o /dev/null -w "%{http_code}" http://localhost:3000/` prints `200`. Allow up to 60 seconds; poll every 5 seconds with `sleep 5`.

## Preconditions

- Port 3000 is free before Setup. If something already answers on it, stop it first (see Teardown) and start again.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w "%{http_code}" http://localhost:3000/health` | prints `200` |
| 2 | `curl -s http://localhost:3000/health` | prints exactly `{"status":"ok","service":"assistant"}` |
| 3 | `curl -s -D - -o /dev/null http://localhost:3000/health` | the headers include `Content-Type: application/json` (charset suffix allowed) |
| 4 | `curl -s http://localhost:3000/` | prints `Hello World!` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop whatever listens on port 3000 (PowerShell):

```powershell
Get-NetTCPConnection -LocalPort 3000 -State Listen | Select-Object -ExpandProperty OwningProcess | ForEach-Object { Stop-Process -Id $_ -Force }
```
