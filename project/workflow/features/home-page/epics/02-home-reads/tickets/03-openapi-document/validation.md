# Validation 03 · OpenAPI document

Feature: `home-page` · Epic: `02-home-reads` · Ticket: `03-openapi-document`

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
| 1 | GET http://localhost:5162/openapi/v1.json | 200, a JSON document with `openapi` and `paths` |
| 2 | Read the keys of `paths` | Include `/health`, `/home/attention`, `/home/recent`, `/home/upcoming`, `/home/sources` |
| 3 | Read the `operationId` of the four `/home/...` GET operations | `ListAttention`, `ListRecentItems`, `ListUpcoming`, `DescribeSources` |
| 4 | Read `components.schemas.Tone` | A string enum with exactly `neutral`, `accent`, `ok`, `warn`, `danger` |
| 5 | Read `components.schemas.Lifecycle` | A string enum with `draft`, `validated`, `published`, `hook`, `deprecated`, `in-review`, `approved`, `superseded` |
| 6 | Check the file `services/titration/openapi/titration.json` | Exists and lists the same five paths |
| 7 | `git status --porcelain services/titration/openapi` | Prints nothing |
| 8 | Read `services/titration/README.md` | Says where the OpenAPI document is and that the web generates its types from it |
| 9 | Stop the dev server; `pnpm --filter @titration/titration test` | Exits 0, 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup (if still running)
```
