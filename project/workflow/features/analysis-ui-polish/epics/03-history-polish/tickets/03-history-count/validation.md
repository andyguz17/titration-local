# Validation 03 · The History count never lies

Feature: `analysis-ui-polish` · Epic: `03-history-polish` · Ticket: `03-history-count`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`, in a terminal where `ANTHROPIC_API_KEY` is set. Every shell command carries the literal `env PATH=… DOTNET_ROOT=… SSL_CERT_DIR=…` prefix; copy it exactly.

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web exec vitest run --reporter=verbose src/stores/analyses.test.ts
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui build
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs python3 /home/andres/Helios/titration/.claude/workflow/features/analysis-ui-polish/start_stack.py --detach --log /tmp/analysis-ui-polish-stack.log
```

Ready when: `check` and `test` exit 0, the vitest output contains `✓` for `saveVersion refreshes the versions so the count follows` and `a failed saveVersion leaves the versions as they were`, `curl -s -o /dev/null -w "%{http_code}" http://localhost:5204` prints `200` and `curl -s http://localhost:3030/health` contains `"database":"available"` (poll every 15 s, up to 3 minutes). No other stack on ports 5204 and 3030.

Browser: the Playwright tools, window 1440 × 900.

Fallback when the Playwright tools cannot start a browser (`Chromium distribution 'chrome' is not found`): drive the page with `node /home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/.playwright-mcp/ui.mjs <steps.json>` (write step files under `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/.playwright-mcp/steps/`). Steps are a JSON list of objects with `do`: `goto` (url), `click` (role+name or selector, nth), `fill` (role/selector + text), `press` (key), `waitText` (text), `waitGone`, `wait` (ms), `text` (selector), `count` (selector), `body` (find), `snapshot` (selector), `attr` (role/selector + attr), `eval` (js expression string returning JSON), `resize` (width, height), `reload`, `url`. `eval` is the equivalent of `browser_evaluate`; `click` by role+name of `browser_click`; `press` of `browser_press_key`; `waitText` of `browser_wait_for`. The viewport is already 1440 × 900. Each run is a fresh browser: put the whole sequence of one ticket in one steps file and read the log.

## Preconditions

- The analysis `tests-pending-at-discharge` exists (the seed). The person may edit and save versions of it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Navigate to `http://localhost:5204/analyses`, click `Tests Pending at Discharge`, wait for the views line (`Editor`, `Document`, `Runs`, `History`) | The analysis page; History was not opened in this tab |
| 2 | Wait up to 10 s for the counts to arrive (the Runs and History counts render together, about 3 s after the views line; poll, or `wait` 5000 ms with the driver), then `browser_evaluate`: `seg = [...document.querySelectorAll('a, button')].find(x => x.textContent.trim().startsWith('History'))`; return `seg.textContent.replace(/\s+/g, ' ').trim()` | `History N` with N a number ≥ 1 (note N), or `History` alone if History then lists no version |
| 3 | Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/history`, count the rows under `Working copy` | The count equals N from step 2 |
| 4 | Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/editor`, click the row `Pending tests in the period`, click `Show code`, click at the end of the code text, press `End`, type `\n-- polish check`, wait for the text `Unsaved changes` | The head says `Unsaved changes` |
| 5 | `browser_evaluate`: `window.__polish = 'kept'; return location.href` | The editor URL |
| 6 | Click `Save version`, type `polish check` in the message field, confirm with the `Save version` button of the box, wait until the text `Unsaved changes` is gone | The head no longer says `Unsaved changes` |
| 7 | `browser_evaluate`: as step 2 plus `window.__polish` and `location.href` | `History N+1`; `__polish` is `kept`; the URL is the one of step 5 |
| 8 | `browser_evaluate`: the selected row of the block list (`[aria-current="true"]` or `[data-current]`) | Still `Pending tests in the period` |
| 9 | Navigate to `http://localhost:5204/analyses/tests-pending-at-discharge/history`, count the rows under `Working copy` | N+1 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs aspire stop --apphost /home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish/apphost/apphost.cs
```
