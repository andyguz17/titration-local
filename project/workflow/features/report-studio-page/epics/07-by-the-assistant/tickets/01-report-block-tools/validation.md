# Validation 01 · Report tools by block

Feature: `report-studio-page` · Epic: `07-by-the-assistant` · Ticket: `01-report-block-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It checks effects (the page, the report's version, the line that names the version), never the wording of an answer of the Assistant.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3800/health` both print `200`.

Step 12 runs in `/home/andres/Helios/titration/.claude/worktrees/report-studio-page` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

## Preconditions

- `H` means `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor'`; `T` means `http://localhost:5962`. Type them literally in every command.
- No data is prepared: steps 1 to 3 make the Conversation, the analysis and the report through the product.
- The figures of the report are drawn inside the iframe `artifact-frame.html`; read them through it.
- `BLOCKS` means: `curl -s H T/reports/pages/R | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['version']);[print(i,b['kind'],b['title'],b.get('writtenBy','')) for i,b in enumerate(d['blocks'])]"`.
- Every request to the Assistant waits until the composer can send again, up to 5 minutes.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Probe. Open `http://localhost:5974`, start a new Conversation, send "Hello" and wait up to 2 minutes | The Assistant answers with text and no error line. If the turn ends with an error (for example a rejected key), stop and report `environment: the Assistant does not answer`, not a failure of the ticket |
| 2 | In the same Conversation send "Make an analysis of the patients by gender with a bar chart, a table and the total number of patients" | An analysis opens on the right with a chart and a table. Note the id after `/conversations/` in the address as C |
| 3 | Press Save to Library, then Create report, and wait until the report opens | The address holds `?report=<id>` (note it as R); the top bar shows "Report studio"; the page shows the dashed lines "Write an opening here, or ask the Assistant to write it" and "Write what you want the committee to decide" |
| 4 | Run BLOCKS | `1.0.0`; block 0 is `place Opening`; the last block is `place For decision`; two or more `part` blocks between them. Note the title of the first part as P, the number of blocks as N, and the lines as ORDER. Note `analysis.id` of `curl -s H T/reports/pages/R` as A |
| 5 | Send `Take "P" out of the report` (P typed as its title) | The Conversation shows one new line "Version 1.1.0 of the report"; the version button of the report shows 1.1.0; the part titled P is no longer on the page |
| 6 | Run BLOCKS; then `curl -s H T/reports/pages/R/versions \| python3 -c "import json,sys;v=json.load(sys.stdin)[0];c=v['change'];print(v['version'],v['madeWith'],bool(c.get('sentence')),'action' in c)"` | `1.1.0`; N-1 blocks, none titled P, the others in the order of ORDER. Then `1.1.0 assistant True False` |
| 7 | `curl -s H T/analyses/A \| grep -c "P"` (P typed as its title) | `1` or more: the analysis still has the part |
| 8 | Send `Put "P" back in the report as the first part, right under the opening`; then run BLOCKS | One new line "Version 1.2.0 of the report"; BLOCKS prints `1.2.0`, N blocks, block 1 is `part P`, and P appears once |
| 9 | Send `Move "P" so that it is the last part, right before "For decision"`; then run BLOCKS | One new line "Version 1.3.0 of the report"; BLOCKS prints `1.3.0`, N blocks, block N-2 is `part P`, the last block is `place For decision`, and the other blocks keep the order of ORDER |
| 10 | Send "Write the opening: two sentences that say what this report shows"; then run BLOCKS | One new line "Version 1.4.0 of the report"; BLOCKS prints `1.4.0`, and block 0 is `text <a title> assistant`. On the page the dashed line "Write an opening here, or ask the Assistant to write it" is gone, a text stands there with no border, and the page shows no tag "Typed by you" |
| 11 | `curl -s H http://localhost:3800/capabilities > /tmp/rsp-0701-cap.json; grep -c '::figure' /tmp/rsp-0701-cap.json` | `0` |
| 12 | Offline: `pnpm --filter @titration/mcp test 2>&1 \| grep -E 'Passed!\|Failed!\|failed' \| tail -3` | A line with `Passed!` and none with `Failed!` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. A failure of step 1 is reported as an environment problem.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X POST http://localhost:5974/api/assistant/conversations/delete -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'Content-Type: application/json' -d '{"ids":["C"]}'; rm -f /tmp/rsp-0701-*
```
