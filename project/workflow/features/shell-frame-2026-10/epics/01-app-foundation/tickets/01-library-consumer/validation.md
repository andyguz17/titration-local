# Validation 01 · Library consumer

Feature: `shell-frame` · Epic: `01-app-foundation` · Ticket: `01-library-consumer`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web build
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Check the exit code of `pnpm --filter @titration/web build` from Setup | 0 |
| 2 | `grep -rlE "@helios/ui/styles.css" apps/web/src` | At least one file listed |
| 3 | `grep -rnE "^@import" apps/web/src/index.css` | Three lines in this order: one containing `tailwindcss`, one containing `@helios/ui/styles.css`, one containing `theme.css` |
| 4 | `test -f apps/web/src/theme.css && grep -c -- "--sidebar-width" apps/web/src/theme.css` | A number greater than 0 |
| 5 | `grep -rnE "#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?\b" apps/web/src --include=*.ts --include=*.tsx --include=*.css \| grep -v "apps/web/src/theme.css"` | No output |
| 6 | Open http://localhost:5184 in the browser and take a snapshot | A heading reading "Titration"; no element with the text of the old placeholder card |
| 7 | Evaluate `getComputedStyle(document.querySelector('h1')).fontFamily` | Contains "Figtree" |
| 8 | Evaluate `getComputedStyle(document.body).backgroundColor` | Not `rgba(0, 0, 0, 0)` and not `rgb(255, 255, 255)` |
| 9 | Read the browser console messages | No message containing "theme" at warning or error level |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
