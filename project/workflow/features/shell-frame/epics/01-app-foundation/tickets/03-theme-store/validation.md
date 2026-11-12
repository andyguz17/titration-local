# Validation 03 · Theme store

Feature: `shell-frame` · Epic: `01-app-foundation` · Ticket: `03-theme-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- The browser used for the steps can run JavaScript on the page (`browser_evaluate`). No colour-scheme emulation is needed: steps compare against whatever the browser reports.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output mentions a test file whose name contains `theme` |
| 2 | Open http://localhost:5184, evaluate `localStorage.clear()`, reload, evaluate `document.documentElement.classList.contains('dark') === matchMedia('(prefers-color-scheme: dark)').matches` | `true` (first visit follows the system) |
| 3 | Evaluate `localStorage.setItem('titration.theme', JSON.stringify({state:{theme: matchMedia('(prefers-color-scheme: dark)').matches ? 'light' : 'dark'},version:0}))`, reload, evaluate `document.documentElement.classList.contains('dark') !== matchMedia('(prefers-color-scheme: dark)').matches` | `true` (the stored choice, opposite of the system, wins) |
| 4 | Evaluate `localStorage.setItem('titration.theme', JSON.stringify({state:{theme:'light'},version:0}))`, reload, evaluate `document.documentElement.classList.contains('dark')` | `false` |
| 5 | Evaluate `localStorage.setItem('titration.theme', JSON.stringify({state:{theme:'dark'},version:0}))`, reload, evaluate `document.documentElement.classList.contains('dark')` | `true` |
| 6 | Evaluate `localStorage.getItem('titration.theme')` | A string containing `"theme":"dark"` |
| 7 | `test -f apps/web/src/stores/theme.ts && echo ok` | `ok` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
