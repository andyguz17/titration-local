# Validation 03 · Page head with the data line

Feature: `home-page` · Epic: `03-web-connection` · Ticket: `03-page-head`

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
- Browser at 1440 × 900.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5184/ | The heading is "Good morning, Maya", "Good afternoon, Maya" or "Good evening, Maya" |
| 2 | Read the line under the heading | Today's date written as weekday, day, month, year (for example "Monday 20 October 2026"), then "Data as of 04:12 today, all four sources receiving" (or "04:12 yesterday" before 04:12), then a link "Sources" |
| 3 | Search the page for "import", "sync", "feed" | None found |
| 4 | Choose "Sources" | URL is http://localhost:5184/data/sources; the Sources page head shows "Sources" |
| 5 | Stop the `titration` dev server; open http://localhost:5184/ | The greeting shows; under it "Could not load the data line." and a "Retry" button |
| 6 | Start the `titration` dev server again (`pnpm --filter @titration/titration dev`), wait until /health answers 200, choose "Retry" | The data line of step 2 appears; the URL did not change and the page did not reload |
| 7 | Stop the dev servers; `pnpm --filter @titration/web test` | Exits 0, 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev servers started in Setup (if still running)
```
