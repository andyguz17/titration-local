# Validation 01 · Palette dialog and commands

Feature: `shell-frame` · Epic: `04-palette` · Ticket: `01-palette-dialog-and-commands`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- Browser 1440 × 900 on Windows or Linux; storage cleared, then `localStorage.setItem('titration.theme', JSON.stringify({state:{theme:'light'},version:0}))` and reload, so the frame starts light whatever the system reports.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output names test files containing `palette` and `shortcuts` |
| 2 | Open http://localhost:5184/, click on the page head, press `Control+k` | A dialog (`[role="dialog"]`) is visible |
| 3 | Evaluate `document.querySelector('[role="dialog"] input').placeholder` | `Ask or search` |
| 4 | Evaluate `[...document.querySelectorAll('[role="dialog"] [cmdk-item], [role="dialog"] [role="option"]')].map(e => e.textContent.trim())` (use the selector that returns rows) | Starts with `Home, Analyses, Reports, CDS Hooks, Tasks, Sources, Transforms, Monitoring, View definitions, FHIR SQL queries, FHIR SQL views, Admin, Toggle theme, Keyboard shortcuts` in that order (further rows allowed after) |
| 5 | Evaluate `document.querySelector('[role="dialog"]').innerText.toLowerCase().includes('type / for assistant commands')` | `true` |
| 6 | Type `sour` into the dialog input; evaluate the row texts as in step 4 | Contains `Sources` and none of the other eleven entry names |
| 7 | Press `Enter`; evaluate `!!document.querySelector('[role="dialog"]')`; read the URL; evaluate `document.querySelector('main h1').textContent` | `false`; URL ends with `/data/sources`; `Sources` |
| 8 | Press `Control+k`, type `theme`, press `Enter`; evaluate `document.documentElement.classList.contains('dark')` and `!!document.querySelector('[role="dialog"]')` | `true`; `false` |
| 9 | Click the topbar "Ask or search" field; evaluate `document.querySelectorAll('[role="dialog"]').length` | `1` |
| 10 | Press `Escape`; evaluate `!!document.querySelector('[role="dialog"]')` and `document.activeElement.textContent.includes('Ask or search') \|\| document.activeElement.closest('header, [data-slot="topbar"]') !== null` | `false`; `true` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
