# Validation 01 · List attention and List recent items

Feature: `home-page` · Epic: `02-home-reads` · Ticket: `01-attention-and-recent`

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
| 1 | GET http://localhost:5162/home/attention | 200, JSON with `items` of length 4 |
| 2 | Read `items[*].kindLabel` in order | "Needs review", "Changes requested", "Run failed", "Broken reference" |
| 3 | Read `items[*].tone` and `items[*].actionLabel` in order | tones `warn`, `accent`, `danger`, `danger`; labels "Review", "Open comment", "Open run", "Fix" |
| 4 | Check every item has non-empty `id`, `title`, `context`, `at`, `target.entry`, `target.id` | All present; every `at` parses as an ISO 8601 date-time; `target.entry` values are `analyses`, `reports`, `analyses`, `reports` |
| 5 | Search the body for `#` followed by hex digits, or the words "color" or "colour" | None found |
| 6 | GET http://localhost:5162/home/recent | 200, `items` of length 4 |
| 7 | Read `items[*].title` and `items[*].lifecycle` | "Tests Pending at Discharge" `published`; "Q3 2026 Executive Briefing" `in-review`; "Physician Benchmarking" `draft`; a title starting "run_01JA7Q" with `lifecycle` null and `typeLabel` "Run" |
| 8 | Read `items[*].byAssistant` | true only on "Q3 2026 Executive Briefing" |
| 9 | Look at the dev server's console after steps 1 and 6 | A log line per request naming the query and an item count of 4 |
| 10 | Stop the dev server; `pnpm --filter @titration/titration test` | Exits 0, 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup (if still running)
```
