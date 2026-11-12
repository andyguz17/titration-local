# Validation 01 · Needs you

Feature: `home-page` · Epic: `04-home-sections` · Ticket: `01-needs-you`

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
| 1 | Open http://localhost:5184/ | A section titled "Needs you" with the count 4 |
| 2 | Read the four rows in order | Kind chips "Needs review", "Changes requested", "Run failed", "Broken reference"; buttons "Review", "Open comment", "Open run", "Fix"; ages "2 h", "5 h", "6 h", "yesterday" |
| 3 | Read the first row's texts | Title "Approve the clinical draft in Tests Pending at Discharge" and context "Interpretation, block 1 · drafted by the assistant, requested by Daniel Reyes" |
| 4 | Take a screenshot and compare the Needs you column with `docs/design/mockups/home/Home-Lead.dc.html` opened in the browser | Same structure: wide left column with the rows, a margin column on the right; chip colours match per row (warning, accent, danger, danger) |
| 5 | Choose "Review" | URL http://localhost:5184/analyses; Analyses marked in the sidebar |
| 6 | Go back; choose "Open comment" | URL http://localhost:5184/reports |
| 7 | Go back; choose "Open run", go back, choose "Fix" | `/analyses`, then `/reports` |
| 8 | Stop the dev servers; `pnpm --filter @titration/web test` | Exits 0, 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev servers started in Setup (if still running)
```
