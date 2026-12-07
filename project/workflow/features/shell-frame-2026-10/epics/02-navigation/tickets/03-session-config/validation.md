# Validation 03 · Session configuration

Feature: `shell-frame` · Epic: `02-navigation` · Ticket: `03-session-config`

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
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output names a test file containing `session` |
| 2 | `node -e "console.log(require('./apps/web/package.json').version)"` | `0.1.0` |
| 3 | `test -f apps/web/src/app.config.ts && test -f apps/web/src/stores/session.ts && echo ok` | `ok` |
| 4 | `grep -rl "Northgate Health" apps/web/src \| grep -v "\.test\." ` | Exactly one line: `apps/web/src/app.config.ts` |
| 5 | `grep -rn "tenant" apps/web/src` | No output |
| 6 | Open http://localhost:5184/ and evaluate `document.querySelector('main h1').textContent` | Ends with `, Maya` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
