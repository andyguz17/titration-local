# Validation 03 · Loading and per-section errors

Feature: `home-page` · Epic: `04-home-sections` · Ticket: `03-loading-and-errors`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from `/home/andres/Helios/titration/.claude/worktrees/home-page`. PowerShell: set each variable with `$env:NAME=value` before its command. Do not start `titration` yet.

```sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200 and GET http://localhost:5162/health does not answer.

## Preconditions

- Ports 5162 and 5184 are free before Setup. Never stop or touch anything on ports 3000 or 5174.
- Browser at 1440 × 900.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/ | The greeting shows; section titles "Needs you", "Pick up where you left off", "Coming up" show |
| 2 | Read each section | "Could not load what needs you.", "Could not load your recent items.", "Could not load scheduled runs.", each with a "Retry" button inside its section; the data line reads "Could not load the data line." |
| 3 | Start the service: `pnpm --filter @titration/titration dev`; wait until http://localhost:5162/health answers 200 | — |
| 4 | Choose "Retry" in Coming up | Coming up shows its three entries; Needs you and Pick up still show their notices; the URL did not change |
| 5 | Choose "Retry" in Needs you, then in Pick up | Each fills with its rows (4 and 4) |
| 6 | Reload the page | All sections load; no notices |
| 7 | Stop the dev servers; `pnpm --filter @titration/web exec vitest run --reporter=verbose` | Exits 0, 0 failed; the output lists loading tests for Needs you, Pick up and Coming up |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev servers started in Setup and step 3 (if still running)
```
