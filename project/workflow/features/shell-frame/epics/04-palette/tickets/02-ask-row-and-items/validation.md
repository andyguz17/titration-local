# Validation 02 · Ask row and items

Feature: `shell-frame` · Epic: `04-palette` · Ticket: `02-ask-row-and-items`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- Browser 1440 × 900 on Windows or Linux; storage cleared.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output names a test whose name contains `ask` or `items` |
| 2 | Open http://localhost:5184/, click the page head, press `Control+k`; evaluate `[...document.querySelectorAll('[role="dialog"] [cmdk-item], [role="dialog"] [role="option"]')].map(e => { const c = e.cloneNode(true); c.querySelectorAll('kbd, [data-slot="kbd"], [data-slot="command-shortcut"]').forEach(k => k.remove()); return c.textContent.trim(); }).at(-1)` | `Ask the assistant: …` (row texts exclude key caps and shortcut hints such as `Enter`) |
| 3 | Evaluate `(() => { const hs = [...document.querySelectorAll('[role="dialog"] [cmdk-group-heading]')].map(h => h.textContent.trim().toLowerCase()); return hs.includes('commands') && !hs.includes('items'); })()` | `true` (a Commands group heading exists and no Items group heading while the registry is empty; the word in the description line does not count) |
| 4 | Type `sour` into the dialog input; evaluate the row texts as in step 2 (whole array) | `["Sources", "Ask the assistant: sour"]` |
| 5 | Select all in the input and type `which analyses ran today`; evaluate the row texts | `["Ask the assistant: which analyses ran today"]` |
| 6 | Evaluate `document.querySelector('[role="dialog"]').innerText.toLowerCase().includes('no results')` | `false` |
| 7 | Press `Enter`; evaluate `!!document.querySelector('[role="dialog"]')`; read the URL | `false`; URL unchanged (still `/`) |
| 8 | Evaluate `document.body.innerText.includes('which analyses ran today')` | `false` |
| 9 | `grep -rn "chat" apps/web/src -i \| grep -v "\.test\."` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
