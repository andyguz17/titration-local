# Validation 01 · The Conversation follows the newest text

Feature: `frame-scroll` · Epic: `04-conversation-follows` · Ticket: `01-web-dock-follow`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same as validation `02-frame-scroll/02-web-frame-height`: run in `/home/andres/Helios/titration/.claude/worktrees/frame-scroll`, every shell command with the literal prefix `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. If the stack is up (`GET http://localhost:5194` answers 200 and `curl -s http://localhost:3020/health` contains `"mcp":"available"`), reuse it; otherwise run that validation's four Setup commands. The Assistant must be enabled (the start script enables it and reads `ANTHROPIC_API_KEY` from the environment; never print it).

Ready when: `GET http://localhost:5194` answers 200 and `/health` contains `"mcp":"available"`. If ports 5194 or 3020 are held by another stack, report `blocked: ports in use`.

Browser: Playwright tools, window 1440 × 900 (fallback: `ui.mjs` in this feature folder). "Evaluate" means `browser_evaluate` with the expression. In steps 3 to 9 every Evaluate runs after the browser has drawn a frame: wrap the expression as `(async () => { await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); return (<expression>); })()`. While a long answer streams the page can stay blocked for a long time (a pre-existing rendering cost, tracked outside this feature); a wrapped Evaluate then returns when the block ends, and the sample counts from that moment. `B` below stands for `document.querySelector('[data-slot="assistant-body"]')`; write it in full in every expression. "Wait" means until the composer shows `Send` again (up to 180 s).

## Preconditions

- The first analysis at http://localhost:5194/analyses exists; the Assistant answers (a 401 from the Assistant means the key is invalid: report `blocked: assistant key`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check` then, same prefix, `pnpm --filter @titration/web exec vitest run --reporter=verbose src/shell 2>&1 \| grep -i "follow\|scrolled up\|scrolls to the end"` (before the stack starts when it is not up; retry once with `--maxWorkers=4` on a red run under load) | `check` exits 0; at least four passing (`✓`) tests whose names mention following, scrolled up, or scrolling to the end |
| 2 | Navigate to http://localhost:5194/analyses; click the first analysis link `a[href^="/analyses/"]:not([href="/analyses/new"])` (in the main table, not the folder list); click the `Editor` tab (role `tab`; if it cannot be clicked, stay on the overview); click the head button whose name is exactly `Ask` (role `button`, exact match; `Ask or search` and `Ask to add` are other controls); wait 1.5 s | The dock opens on the right with a composer (`[data-slot="assistant-body"]` exists and there is one `textarea`) |
| 3 | Type `Without using any tool, write 300 numbered lines. Line N must read exactly: 'N. The frame stays while the rows scroll.' Nothing else before or after.` in the composer (the composer is the `textarea`); press Enter; every 1 s for 60 s (or until the composer shows `Send`) Evaluate `(() => { const b = document.querySelector('[data-slot="assistant-body"]'); return [b.scrollHeight - b.clientHeight - b.scrollTop, window.scrollY]; })()` | Once the answer is taller than the dock (first value would otherwise be 0 for a short body), every sample has the first value below `30` and the second `0` |
| 4 | Wait; Evaluate the same expression | `[<30, 0]` (the end of the answer is in view) |
| 5 | Type `Without using any tool, write 300 numbered lines. Line N must read exactly: 'N. The rows scroll while the frame stays.' Nothing else before or after.`; press Enter; every 1 s (up to 90 s) Evaluate `(() => { const b = document.querySelector('[data-slot="assistant-body"]'); return b.scrollHeight > 2 * b.clientHeight; })()` until it is `true`; note whether the composer still shows `Stop` (the answer is still streaming); then Evaluate `(() => { const b = document.querySelector('[data-slot="assistant-body"]'); b.scrollTop = Math.max(0, b.scrollTop - 400); return b.scrollTop; })()` and keep the value as `T` | A number `T` > 0 |
| 6 | Every 1 s for 15 s Evaluate `(() => { const b = document.querySelector('[data-slot="assistant-body"]'); return [b.scrollTop, b.scrollHeight]; })()` | The first value stays equal to `T` in every sample (the view never jumps back to the end on its own); the second value grows at least once when the composer still showed `Stop` at the scroll-up (text keeps arriving below without moving the view); if the answer had already finished, the growth is not required |
| 7 | Evaluate `(() => { const b = document.querySelector('[data-slot="assistant-body"]'); b.scrollTop = b.scrollHeight; return true; })()`; then every 2 s for 20 s (or until `Send` shows) Evaluate `(() => { const b = document.querySelector('[data-slot="assistant-body"]'); return b.scrollHeight - b.clientHeight - b.scrollTop; })()` | Every sample below `30` (the follow resumed) |
| 8 | Wait; Evaluate `(() => { const b = document.querySelector('[data-slot="assistant-body"]'); b.scrollTop = 0; return b.scrollTop; })()`; type `Say only: done.`; press Enter; wait 2 s; Evaluate `(() => { const b = document.querySelector('[data-slot="assistant-body"]'); return [b.scrollHeight - b.clientHeight - b.scrollTop < 30, window.scrollY]; })()` | `0` then `[true, 0]` (sending went to the end) |
| 9 | Wait; click the dock's new Conversation control (`New conversation`); type `Say only: hello.`; press Enter; wait; click the first Conversation's tab (the one of step 3); Evaluate `(() => { const b = document.querySelector('[data-slot="assistant-body"]'); return b.scrollHeight - b.clientHeight - b.scrollTop < 30; })()` | `true` (the reopened Conversation shows its end) |
| 10 | Evaluate `document.scrollingElement.scrollHeight - document.scrollingElement.clientHeight` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

This is the last stack validation of the feature: `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet aspire stop --apphost /home/andres/Helios/titration/.claude/worktrees/frame-scroll/apphost`.
