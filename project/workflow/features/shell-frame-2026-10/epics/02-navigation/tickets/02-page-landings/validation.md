# Validation 02 · Page landings

Feature: `shell-frame` · Epic: `02-navigation` · Ticket: `02-page-landings`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output names a test file containing `greeting` |
| 2 | For each pair, open the URL and evaluate `[...document.querySelectorAll('main h1')].map(h => h.textContent)`: `/analyses`, `/reports`, `/cds-hooks`, `/tasks`, `/data/sources`, `/data/transforms`, `/data/monitoring`, `/explore/view-definitions`, `/explore/sql-queries`, `/explore/sql-views`, `/admin` | Exactly one element each: `["Analyses"]`, `["Reports"]`, `["CDS Hooks"]`, `["Tasks"]`, `["Sources"]`, `["Transforms"]`, `["Monitoring"]`, `["View definitions"]`, `["FHIR SQL queries"]`, `["FHIR SQL views"]`, `["Admin"]` |
| 3 | On http://localhost:5184/admin evaluate `document.querySelector('main').innerText.trim()` | `Admin` (nothing else) |
| 4 | Open http://localhost:5184/ and evaluate `document.querySelector('main h1').textContent` | Starts with `Good morning, Maya`, `Good afternoon, Maya` or `Good evening, Maya`, matching the current local hour (before 12, 12 to 17, 18 or later) |
| 5 | `ls apps/web/src/pages \| wc -l` | `12` |
| 6 | `ls apps/web/src/pages/*/routes.tsx \| wc -l` | `12` |
| 7 | `grep -rn "Hooks list\|coming soon\|Coming soon" apps/web/src` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
