# Validation 01 · Topbar and theme toggle

Feature: `shell-frame` · Epic: `03-topbar-and-menu` · Ticket: `01-topbar-and-theme-toggle`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- Browser 1440 × 900 on Windows or Linux; storage cleared (`localStorage.clear()` then reload); then `localStorage.setItem('titration.theme', JSON.stringify({state:{theme:'light'},version:0}))` and reload, so the frame starts light whatever the system reports.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output names a test file containing `platform` |
| 2 | Open http://localhost:5184/ and snapshot | Above the page head: text "Ask or search", key caps "Ctrl" and "K", a theme toggle button and an avatar reading "MO" |
| 3 | Evaluate `Math.round(document.querySelector('header, [data-slot="topbar"]').getBoundingClientRect().height)` | `53` |
| 4 | Evaluate `document.querySelector('[aria-label="Maya Okafor"]')?.textContent.trim()` | `MO` |
| 5 | Evaluate `document.documentElement.classList.contains('dark')` | `false` |
| 6 | Click the theme toggle (button whose accessible name contains "theme" or "dark" or "light"); evaluate `document.documentElement.classList.contains('dark')` | `true` |
| 7 | Evaluate `getComputedStyle(document.body).backgroundColor` and compare with the value before step 6 | Different |
| 8 | Reload; evaluate `document.documentElement.classList.contains('dark')` | `true` |
| 9 | Click the theme toggle again; evaluate `document.documentElement.classList.contains('dark')` | `false` |
| 10 | `grep -rln "⌘\|Ctrl" apps/web/src \| grep -v "platform"` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
