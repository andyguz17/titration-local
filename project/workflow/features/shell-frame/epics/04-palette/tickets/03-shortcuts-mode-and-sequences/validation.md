# Validation 03 · Shortcuts mode and G sequences

Feature: `shell-frame` · Epic: `04-palette` · Ticket: `03-shortcuts-mode-and-sequences`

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
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output names a test whose name contains `shortcut` |
| 2 | Open http://localhost:5184/, click the page head, press `?` | A `[role="dialog"]` is visible |
| 3 | Evaluate `document.querySelector('[role="dialog"]').innerText` | Contains, in order: `Keyboard shortcuts`, `Everywhere`, `Ask or search`, `Ask about the selection`, `Open or close the assistant`, `Go to Home`, `Go to Analyses`, `Go to Reports`, `Show shortcuts`, `In the assistant`, `Commands`, `Add context`, `Back to the page`, `In an analysis`, `Run the selected block`, `Next proposed change`, `Accept the proposed change`, `Save a version` |
| 4 | Evaluate `document.querySelectorAll('[role="dialog"] kbd').length >= 14 && document.querySelector('[role="dialog"]').innerText.includes('Ctrl') && !document.querySelector('[role="dialog"]').innerText.includes('⌘')` | `true` |
| 5 | Press `Escape`; evaluate `!!document.querySelector('[role="dialog"]')` | `false` |
| 6 | Click the avatar "MO", click the menu item "Keyboard shortcuts"; evaluate `document.querySelector('[role="dialog"]')?.textContent.includes('Everywhere')` | `true` |
| 7 | Press `Escape`; press `Control+k`; type `?` in the input; evaluate `document.querySelector('[role="dialog"] input').value` and `document.querySelector('[role="dialog"]').textContent.includes('Everywhere')` | `?`; `false` |
| 8 | Press `Escape`; click the page head; press `g` then `a` within half a second; read the URL and `document.querySelector('main h1').textContent` | Ends with `/analyses`; `Analyses` |
| 9 | Press `g` then `r`; read the URL | Ends with `/reports` |
| 10 | Press `g` then `h`; read the URL and the page head | Ends with `/` (root); head starts with `Good` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
