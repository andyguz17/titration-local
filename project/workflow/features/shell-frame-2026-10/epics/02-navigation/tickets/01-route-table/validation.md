# Validation 01 · Route table

Feature: `shell-frame` · Epic: `02-navigation` · Ticket: `01-route-table`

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
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output lists at least 3 test files passing |
| 2 | Open http://localhost:5184/ and snapshot | A `main` element containing a heading "Home" |
| 3 | Open http://localhost:5184/data/sources and snapshot | A heading "Sources" inside `main` |
| 4 | Open http://localhost:5184/explore/sql-views and snapshot | A heading "FHIR SQL views" inside `main` |
| 5 | Open http://localhost:5184/admin and snapshot | A heading "Admin" inside `main` |
| 6 | Open http://localhost:5184/nowhere and evaluate `document.querySelector('main h1') === null` | `true` |
| 7 | Evaluate `!!document.querySelector('main')` on the same page | `true` |
| 8 | `grep -rlE "from ['\"]react-router" apps/web/src --include=*.ts --include=*.tsx \| grep -v "^apps/web/src/shell/"` | No output |
| 9 | `grep -rn "Mappings" apps/web/src` | No output |
| 10 | `node -e "console.log(Object.keys(require('./apps/web/package.json').dependencies))"` | Contains `react-router` and not `react-router-dom` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
