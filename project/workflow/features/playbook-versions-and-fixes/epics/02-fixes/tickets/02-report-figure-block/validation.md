# Validation 02 · A figure whose block is a condition or a list

Feature: `playbook-versions-and-fixes` · Epic: `02-fixes` · Ticket: `02-report-figure-block`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3600/health` prints `200`.

## Preconditions

- Offline steps (1 and 2) run in `/home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes`, with this literal prefix in front of the command, written `PRE` below: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- Shell preamble, typed once: `T=http://localhost:5762; A=http://localhost:3600; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')`.
- Send a message by typing it in the composer named `Message to the Assistant` and pressing Enter once. Never click the send button afterwards: while a turn runs it is `Stop`.
- "The turn has ended" means the composer has no button named `Stop` and shows `Send` again. Wait for it by condition, up to 900 s; never a fixed sleep. If the Assistant asks a question or shows a plan to confirm, answer `Yes, go ahead` and wait again.
- What the Assistant writes is not checked, only what exists afterwards.
- The test data is made in the steps: conversation K, analysis AN, report R, all titled with `VALFIG`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `PRE pnpm --filter @titration/web exec vitest run src/artifact-frame/frame/piece.test.tsx src/artifact-frame/frame/page-jsx.test.tsx --reporter=verbose` | Exit code 0, no failed test; among the passed tests there is one about a block written as a condition, one about a block written as a list, and one about the page's own style when a block is shown alone |
| 2 | Offline: `cd services/titration && PRE dotnet test Titration.Tests -nologo --filter "FullyQualifiedName~PageBlockLinesTests\|FullyQualifiedName~PageAnalysisDiffersTests" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -3` | One `Passed!` line with `Total:` 3 or more; no `Failed!`, no `No test matches` |
| 3 | Open `http://localhost:5774`, send `Make an analysis titled VALFIG Results by status: the number of laboratory results by status, shown as a bar chart and a table.` and wait for the turn to end. Read K from the address `/conversations/K` | A panel named `Analysis` is open on the right with `VALFIG` in its title; the address has `analysis=<id>` (note it as AN) |
| 4 | Press `Save to Library` in the header of the panel | Within 30 s the button `Save to Library` is gone; `curl -s "${H[@]}" $T/analyses/AN \| python3 -c "import json,sys;print(json.load(sys.stdin)['inLibrary'])"` prints `True` |
| 5 | Send `Make a report titled VALFIG Report from this analysis, with the bar chart as a figure and one short paragraph.` and wait for the turn to end. Then `curl -s "${H[@]}" "$T/reports/pages?conversationId=K" \| python3 -c "import json,sys;print([(r['id'],r['title']) for r in json.load(sys.stdin)])"` | One report with `VALFIG` in its title (note its id as R). `curl -s "${H[@]}" $T/reports/pages/R \| python3 -c "import json,sys;print(json.load(sys.stdin)['source'].count('::figure'))"` prints `1` or more |
| 6 | Open `http://localhost:5774/conversations/K?report=R` and wait (up to 60 s) until `document.querySelectorAll('figure').length` is 1 or more and no element with `role="status"` inside a `figure` is left | A panel named `Report` shows `VALFIG Report` |
| 7 | One `browser_evaluate`: `() => ({ notShown: document.body.innerText.includes('This piece could not be shown'), frames: [...document.querySelectorAll('figure iframe')].map(f => Math.round(f.getBoundingClientRect().height)), lines: [...document.querySelectorAll('figure')].map(f => f.innerText.includes('From the analysis')) })` | `notShown` is `false`; `frames` has as many entries as the report has figures (1 or more) and every one is above `0`; every entry of `lines` is `true` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). K, AN and R are replaced by the ids noted.

```sh
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
curl -s -X DELETE "${H[@]}" http://localhost:5762/reports/pages/R
curl -s -X DELETE "${H[@]}" http://localhost:5762/analyses/AN
curl -s -X POST "${H[@]}" http://localhost:5762/reports/pages/delete-by-conversation -d '{"conversationIds":["K"]}'
curl -s -X POST "${H[@]}" http://localhost:5762/analyses/pages/delete-by-conversation -d '{"conversationIds":["K"]}'
curl -s -X POST "${H[@]}" http://localhost:3600/conversations/delete -d '{"ids":["K"]}'
```
