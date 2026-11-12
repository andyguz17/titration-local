# Validation 02 · Pick up and Coming up

Feature: `home-page` · Epic: `04-home-sections` · Ticket: `02-margin`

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
| 1 | Open http://localhost:5184/ | In the right-hand margin a section "Pick up where you left off" and under it "Coming up" |
| 2 | Read Pick up in order | "Tests Pending at Discharge" with badge "Published" and "3 h"; "Q3 2026 Executive Briefing" with "In review", the Assistant mark and "4 h"; "Physician Benchmarking" with "Draft" and "yesterday"; an item starting "run_01JA7Q" with badge "Run" |
| 3 | Read Coming up in order | Three entries, each with a time like "Tue 21 Oct 06:00": "Tests Pending at Discharge" "last run ok", "Minimum Retest Interval" "last run failed" (bold, warning colour), "Tests Pending at Discharge" "Shadow preview" |
| 4 | Look for a "Schedules" link in Coming up | None |
| 5 | Compare the margin with `docs/design/mockups/home/Home-Lead.dc.html` opened in the browser | Same order and structure (pass-1 sidebar differences are expected, pending row 59) |
| 6 | Resize to 1440 × 600 and scroll the page down | The margin stays in view |
| 7 | Choose "Q3 2026 Executive Briefing" | URL http://localhost:5184/reports |
| 8 | Go back; choose "Tests Pending at Discharge" in Pick up | URL http://localhost:5184/analyses |
| 9 | Stop the dev servers; `pnpm --filter @titration/web test` | Exits 0, 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev servers started in Setup (if still running)
```
