# Validation 02 · Block head: the visible actions and the ⋯ menu

Feature: `analysis-ui-polish` · Epic: `02-block-head` · Ticket: `02-block-actions-menu`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`, in a terminal where `ANTHROPIC_API_KEY` is set. Every shell command carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix; copy it exactly.

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui build
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs python3 /home/andres/Helios/titration/.claude/workflow/features/analysis-ui-polish/start_stack.py --detach --log /tmp/analysis-ui-polish-stack.log
```

Ready when: the two pnpm commands exit 0, `curl -s -o /dev/null -w "%{http_code}" http://localhost:5204` prints `200` and `curl -s http://localhost:3030/health` contains `"database":"available"` (poll every 15 s, up to 3 minutes). No other stack on ports 5204 and 3030.

Browser: the Playwright tools (`browser_navigate`, `browser_click`, `browser_snapshot`, `browser_press_key`, `browser_evaluate`, `browser_wait_for`), window 1440 × 900.

Fallback when the Playwright tools cannot start a browser (`Chromium distribution 'chrome' is not found`): drive the page with `node /home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/.playwright-mcp/ui.mjs <steps.json>` (write step files under `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/.playwright-mcp/steps/`). Steps are a JSON list of objects with `do`: `goto` (url), `click` (role+name or selector, nth), `fill` (role/selector + text), `press` (key), `waitText` (text), `waitGone`, `wait` (ms), `text` (selector), `count` (selector), `body` (find), `snapshot` (selector), `attr` (role/selector + attr), `eval` (js expression string returning JSON), `resize` (width, height), `reload`, `url`. `eval` is the equivalent of `browser_evaluate`; `click` by role+name of `browser_click`; `press` of `browser_press_key`; `waitText` of `browser_wait_for`. The viewport is already 1440 × 900. Each run is a fresh browser: put the whole sequence of one ticket in one steps file and read the log.

## Preconditions

- The analysis `tests-pending-at-discharge` exists with its blocks (the seed). Block 1 is a Commentary, block 2 a Query.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/editor`, wait for the text `1 · Commentary` | The block list on the left and the detail of block 1 on the right |
| 2 | `browser_evaluate`: in the detail head, the element containing `1 · Commentary` and the `h2` title; return `{labelBottom: label.getBoundingClientRect().bottom, titleTop: h2.getBoundingClientRect().top, actions: [...head.querySelectorAll('button')].map(b => b.getAttribute('aria-label') \|\| b.textContent.trim())}` | `titleTop` ≥ `labelBottom`; `actions` is exactly `["Remove from document", "Ask to add", "Show code", "Block actions"]` (the first may read `Add to document` if the block is out of the Document) |
| 3 | Click the row `Pending tests in the period` in the block list, wait for `2 · Query` | Detail of block 2 |
| 4 | `browser_evaluate`: the buttons of the detail head as in step 2 | Exactly `["Remove from document" or "Add to document", "Ask to add", "Show code", "Run block", "Block actions"]`; no button reads `Move up`, `Move down`, `Delete` or `Add block after` |
| 5 | Click the button `Block actions` | A menu with the items `Add block after`, `Move up`, `Move down`, `Delete block`, in that order |
| 6 | Click `Move down` | The block list shows `Pending tests in the period` as the third row; the detail still shows `Pending tests in the period` with the label `3 · Query` |
| 7 | Click `Block actions`, then `Move up` | `Pending tests in the period` is the second row again, label `2 · Query` |
| 8 | Click `Block actions`, press `Escape` | The menu is closed; no item `Move up` is visible |
| 9 | Click `Block actions`, click `Delete block` | A confirmation appears with a `Cancel` button; click `Cancel` | 
| 10 | Click the button `Remove from document` (or `Add to document`) | Its `aria-label` flips to the other text and `aria-pressed` flips; click it again to restore |
| 11 | Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/history`, click the first version row below `Working copy`, click `Open read-only`, wait for the block detail | The detail head's buttons are exactly `["Show code"]` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs aspire stop --apphost /home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/apphost/apphost.cs
```
