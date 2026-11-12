# Validation 02 · List upcoming and Describe sources

Feature: `home-page` · Epic: `02-home-reads` · Ticket: `02-upcoming-and-sources`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from `/home/andres/Helios/titration/.claude/worktrees/home-page`.

```sh
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
pnpm --filter @titration/titration dev
```

Ready when: GET http://localhost:5162/health answers 200.

## Preconditions

- Port 5162 is free before Setup. Never stop or touch anything on ports 3000 or 5174.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | GET http://localhost:5162/home/upcoming | 200, `items` of length 3 |
| 2 | Read `items[*].title`, `note`, `tone` in order | "Tests Pending at Discharge" "last run ok" `neutral`; "Minimum Retest Interval" "last run failed" `warn`; "Tests Pending at Discharge" "Shadow preview" `neutral` |
| 3 | Read `items[*].at` | ISO 8601 date-times, ascending, all after the current time; every `target.entry` is `analyses` |
| 4 | GET http://localhost:5162/home/sources | 200; `summary` "all four sources receiving"; `tone` `neutral`; `lastDataAt` is an ISO date-time whose local time is 04:12 |
| 5 | Search both bodies for "import", "sync", "feed", or `#` followed by hex digits | None found |
| 6 | GET http://localhost:5162/home/attention | Still 200 with 4 items (ticket 01 unchanged) |
| 7 | Stop the dev server; `pnpm --filter @titration/titration test` | Exits 0, 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup (if still running)
```
