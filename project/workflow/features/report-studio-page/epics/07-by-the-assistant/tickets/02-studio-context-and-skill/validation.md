# Validation 02 · What the Assistant knows about the studio

Feature: `report-studio-page` · Epic: `07-by-the-assistant` · Ticket: `02-studio-context-and-skill`

The validator runs exactly these steps and nothing else. It never opens source code beyond the greps and counts written below, and never investigates a failure. It checks effects (the page, the report's version, the line that names the version), never the wording of an answer of the Assistant.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3800/health` both print `200`.

Offline steps (2 to 5) run in `/home/andres/Helios/titration/.claude/worktrees/report-studio-page` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

## Preconditions

- `H` means `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor'`; `T` means `http://localhost:5962`; `S` means `services/assistant/.agent/skills`; `F` means `S/product/report-from-analysis/SKILL.md`. Type them literally in every command.
- No data is prepared: steps 1, 6 and 7 make the Conversation, the analysis and the report through the product.
- `BLOCKS` means: `curl -s H T/reports/pages/R | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['version']);[print(i,b['kind'],b['title'],b.get('writtenBy','')) for i,b in enumerate(d['blocks'])]"`.
- Every request to the Assistant waits until the composer can send again, up to 5 minutes.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Probe. Open `http://localhost:5974`, start a new Conversation, send "Hello" and wait up to 2 minutes | The Assistant answers with text and no error line. If the turn ends with an error (for example a rejected key), stop and report `environment: the Assistant does not answer`, not a failure of the ticket |
| 2 | Offline: `wc -l < F; head -5 F; for t in 'Report studio' 'place' 'Typed by you' 'Take out of the report' 'Move up'; do printf '%s: ' "$t"; grep -cF -- "$t" F; done` | A number below `150`; the head shows `name: report-from-analysis`, a `description:` line and `kind: product`; every count is `1` or more |
| 3 | Offline: `grep -ciE 'no longer\|used to\|formerly\|previously\|anymore' F S/pages/page-report-editor/SKILL.md S/pages/page-report-document/SKILL.md S/pages/page-reports/SKILL.md S/blocks/report-section/SKILL.md; sed -n '/^## Writing a report/,/^## /p' services/assistant/.agent/agents/assistant.md \| grep -ciE 'no longer\|used to\|formerly\|previously\|anymore'; grep -c '::figure' F` | Five lines ending in `:0`, then `0`, then `0` |
| 4 | Offline: `curl -s H http://localhost:3800/capabilities > /tmp/rsp-0702-cap.json; for t in $(grep -o 'titration_[a-z_]*' F \| sort -u); do printf '%s ' "$t"; grep -c "\"$t\"" /tmp/rsp-0702-cap.json; done` | Five or more lines, each ending with `1` or more |
| 5 | Offline: `pnpm --filter @titration/assistant test 2>&1 \| grep -E 'Tests \|Test Files \|failed' \| tail -5` | A summary line with passed tests and no `failed` |
| 6 | In the Conversation of step 1 send "Make an analysis of the patients by gender with a bar chart, a table and the total number of patients" | An analysis opens on the right with a chart and a table. Note the id after `/conversations/` in the address as C |
| 7 | Press Save to Library, then Create report, and wait until the report opens. Run BLOCKS | The address holds `?report=<id>` (note it as R); the top bar shows "Report studio". BLOCKS prints `1.0.0` and the last block is `place For decision` |
| 8 | Send "What can I do on this page?"; then run BLOCKS | The Assistant answers with text and no error line; the Conversation shows no line "Version … of the report"; BLOCKS still prints `1.0.0` and the same blocks |
| 9 | Send "Write what the committee should decide: the proposal is to review these numbers every month"; then run BLOCKS | The Conversation shows one new line "Version 1.1.0 of the report"; BLOCKS prints `1.1.0` and the last block is `text <a title> assistant`; the other blocks are as in step 7 |
| 10 | Look at the page of the report | The dashed line "Write what you want the committee to decide" is gone; a text stands before Source with no border; the page shows no tag "Typed by you"; the dashed line "Write an opening here, or ask the Assistant to write it" is still there |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. A failure of step 1 is reported as an environment problem.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X POST http://localhost:5974/api/assistant/conversations/delete -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'Content-Type: application/json' -d '{"ids":["C"]}'; rm -f /tmp/rsp-0702-cap.json
```
