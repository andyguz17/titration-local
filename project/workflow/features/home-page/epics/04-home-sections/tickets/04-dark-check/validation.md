# Validation 04 · Dark theme check

Feature: `home-page` · Epic: `04-home-sections` · Ticket: `04-dark-check`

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
| 1 | Open http://localhost:5184/; switch the theme to dark with the Shell's theme toggle | The `html` element has the class `dark`; the page background is dark |
| 2 | Take a screenshot; open `docs/design/mockups/home/Home-Dark.dc.html` in the browser and compare | Same layout and section order as the mockup; chips, badges, "last run failed" warning weight and the Assistant mark visible. Expected differences, which are not failures: the sidebar (organization box, version); no "Ask" button, no "Schedules" link, no "All" filter in Pick up (out of this feature's scope); row texts and dates come from the service's fixed sample, not from the mockup. Light (`Home-Lead.dc.html`) and dark show the same texts |
| 3 | Read every text on the page | All legible: no text with the same colour as its background |
| 4 | Stop the `titration` dev server; reload | The four notices ("Could not load the data line.", "Could not load what needs you.", "Could not load your recent items.", "Could not load scheduled runs.") and their Retry buttons are legible in dark |
| 5 | Start the service again, reload, switch the theme back to light | The page matches step 1 of the Needs you validation (H1) with no dark leftovers |
| 6 | Stop the dev servers; `pnpm --filter @titration/web test` | Exits 0, 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev servers started in Setup (if still running)
```
