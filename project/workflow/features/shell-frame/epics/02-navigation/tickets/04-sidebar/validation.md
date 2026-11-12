# Validation 04 · Sidebar

Feature: `shell-frame` · Epic: `02-navigation` · Ticket: `04-sidebar`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- Browser width at least 1280 px (`browser_resize` 1440 × 900).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0 |
| 2 | Open http://localhost:5184/ and evaluate `document.querySelector('[data-slot="sidebar"], aside, nav')?.textContent` (source text, not the CSS-transformed casing; labels may render uppercase) | Contains, in this order: `Titration`, `Northgate Health`, `Work`, `Home`, `Analyses`, `Reports`, `CDS Hooks`, `Tasks`, `Data`, `Sources`, `Transforms`, `Monitoring`, `Explore`, `View definitions`, `FHIR SQL queries`, `FHIR SQL views`, `Manage`, `Admin` |
| 3 | Snapshot the page | No button, chevron or combobox adjacent to "Northgate Health"; "Northgate Health" is plain text |
| 4 | Evaluate `[...document.querySelectorAll('a')].filter(a => /^(Home|Analyses|Reports|CDS Hooks|Tasks|Sources|Transforms|Monitoring|View definitions|FHIR SQL queries|FHIR SQL views|Admin)$/.test(a.textContent.trim())).every(a => a.querySelector('svg'))` | `true` |
| 5 | Evaluate `[...document.querySelectorAll('[aria-current="page"]')].map(e => e.textContent.trim())` | `["Home"]` |
| 6 | Click the link "Sources"; read the URL; evaluate `[...document.querySelectorAll('[aria-current="page"]')].map(e => e.textContent.trim())` | URL ends with `/data/sources`; `["Sources"]` |
| 7 | Open http://localhost:5184/explore/sql-queries and repeat the evaluation of step 5 | `["FHIR SQL queries"]` |
| 8 | Open http://localhost:5184/nowhere and repeat the evaluation of step 5 | `[]` |
| 9 | Open http://localhost:5184/ and evaluate `(() => { let e = document.querySelector('a[aria-current="page"]'), w = 0; while (e && e !== document.body) { const r = e.getBoundingClientRect(); if (r.left <= 1 && r.width < innerWidth / 2) w = Math.max(w, Math.round(r.width)); e = e.parentElement; } return w; })()` | `295` |
| 10 | `grep -rn "Mappings\|tenant" apps/web/src` | No output |
| 11 | `grep -rnE "<(nav|aside|ul|button)\b" apps/web/src/shell` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
