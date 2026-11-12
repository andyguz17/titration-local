# Validation 02 · User menu

Feature: `shell-frame` · Epic: `03-topbar-and-menu` · Ticket: `02-user-menu`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- Browser 1440 × 900; storage cleared.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output names a test file containing `user-menu` or `UserMenu` |
| 2 | Open http://localhost:5184/ and click the avatar "MO" | A menu opens |
| 3 | Evaluate `document.querySelector('[role="menu"]').innerText` | Contains, in this order: `Maya Okafor`, `maya.okafor@northgate.example`, `Your access`, `Roles: Analyst, Clinical reviewer`, `Provider names: Hidden`, `Assistant works on: De-identified sample`, `Keyboard shortcuts`, `?`, `Sign out`, `Titration v0.1.0 · Helios FHIR Server` |
| 4 | Evaluate `(() => { const m=[...document.querySelectorAll('[role="menuitem"]')].find(e => e.textContent.includes('Sign out')); return m.getAttribute('aria-disabled') === 'true' \|\| m.hasAttribute('disabled') })()` | `true` |
| 5 | Click "Sign out"; evaluate `!!document.querySelector('[role="menu"]')` and read the URL | `true`; URL unchanged |
| 6 | Evaluate `document.querySelector('[role="menu"]').lastElementChild.textContent.trim()` | `Titration v0.1.0 · Helios FHIR Server` |
| 7 | Evaluate `/organi[sz]ation|tenant|role switch|theme/i.test(document.querySelector('[role="menu"]').innerText.replace(/Roles:.*/,''))` | `false` |
| 8 | Press `Escape`; evaluate `!!document.querySelector('[role="menu"]')` and `document.activeElement.getAttribute('aria-label')` | `false`; `Maya Okafor` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
