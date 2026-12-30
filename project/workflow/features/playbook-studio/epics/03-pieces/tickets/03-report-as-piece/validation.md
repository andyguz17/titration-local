# Validation 03 · A report as a piece

Feature: `playbook-studio` · Epic: `03-pieces` · Ticket: `03-report-as-piece`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

MCP is at http://localhost:5760. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5760/health` prints `200`.

Offline steps (17 to 20) run in `/home/andres/Helios/titration/.claude/worktrees/playbook-studio` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

Shell preamble (typed once per shell):

```sh
T=http://localhost:5762; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

How to read and wait in the browser:

- Send a message by typing it in the composer named `Message to the Assistant` and pressing Enter once. Never click the send button afterwards: while a turn runs it is Stop.
- "The turn has ended" means the composer's placeholder reads `Ask a follow-up` again. Wait for it by condition, up to 600 s; never a fixed sleep.
- A number of the report or the page of an analysis may be drawn inside a frame (`iframe`); when a text is not found on the outer page, read it through the frame (`page.frameLocator('iframe')` or `page.frames()`), waiting up to 20 s.
- "Poll" means repeat the request every 2 seconds until the condition holds, for at most the time the step gives.

## Preconditions

- Conversation K (a real one): open `http://localhost:5774`, send `Reply with the single word ready. VALPS33.`, wait for the turn to end, read K from the address `/conversations/K`.
- Analysis A in K, with literal rows:
  1. `curl -s -X POST "${H[@]}" $T/analyses/pages -d '{"title":"VALPS33 Counts","conversationId":"K","origin":{"kind":"assistant"}}'` → 201, note `id` as A.
  2. `curl -s -X PUT "${H[@]}" $T/analyses/A/calculations/totals -d '{"language":"sql","code":"select 42 as total, 7 as second","parameters":[],"reads":[]}'` → 200.
  3. `curl -s -X POST "${H[@]}" $T/analyses/A/calculations/totals/results -d '{"parameters":{}}'`; poll `curl -s "${H[@]}" $T/analyses/A/calculation-results` up to 120 s until its status is `ok`.
  4. `curl -s -X PUT "${H[@]}" $T/analyses/A/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALPS33 Counts\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"First draft"}'` → 200.
- An analysis U outside any studio: `curl -s -X POST "${H[@]}" $T/analyses/pages -d '{"title":"VALPS33 Outside","conversationId":"valps33-plain","origin":{"kind":"assistant"}}'` → 201, note `id` as U; `curl -s -X PUT "${H[@]}" $T/analyses/U/page -d '{"source":"export default function Page() { return null; }","change":"First draft"}'` → 200.
- Draft D: `curl -s -X POST "${H[@]}" $T/playbook-drafts -d '{"conversationId":"K","analysisId":"A"}'` → 201, note `id` as D.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -X POST "${H[@]}" $T/reports/pages -d '{"title":"VALPS33 Outside report","conversationId":"valps33-plain","analysisId":"U"}'` | 409 with `code` `analysis-not-in-library` (no studio there: the rule of today) |
| 2 | `curl -s -X POST "${H[@]}" $T/reports/pages -d '{"title":"VALPS33 Briefing","conversationId":"K","analysisId":"A"}'`; note `id` as R | 201 (the analysis is a piece of the draft of K; it is not in the Library) |
| 3 | `curl -s -X PUT "${H[@]}" $T/reports/pages/R/text -d '{"source":"# VALPS33 Briefing\n\n## Summary\nThe total was {{totals.total}}.\n\n## For discussion\n::to-write \"VALPS33 points for the committee.\"\n","change":"First text"}'` | 200 |
| 4 | `curl -s "${H[@]}" $T/playbook-drafts/D` and `curl -s "${H[@]}" $T/library` | `pieces` has three entries in this order: kind `guide`; `{ kind: "analysis", id: A, name: "VALPS33 Counts" }`; `{ kind: "report", id: R, name: "VALPS33 Briefing" }`. The Library lists nothing titled `VALPS33 Counts` |
| 5 | `curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D/pieces/analysis/A`, then `curl -s "${H[@]}" $T/playbook-drafts/D` | 409 with `code` `used_by_report` and `reports` holding one entry with `id` R and `name` `VALPS33 Briefing`; the draft still has the three pieces of step 4 |
| 6 | Open `http://localhost:5774/conversations/K?playbook=D` | The strip shows `Guide for the Assistant` (`Always`), `VALPS33 Counts` (`Analysis`), `VALPS33 Briefing` (`Report`) and `Add an analysis or a report`, in this order |
| 7 | Press `VALPS33 Briefing` in the strip | The address holds `piece=R`; the line `Each section says where its content comes from. Numbers always come from an analysis.` shows; the line `Preview with Northgate Health data` does not |
| 8 | Read the body of the panel | The title `VALPS33 Briefing`; the heading `Summary` with the sentence `The total was 42.` and the line `Written by the Assistant from the analysis VALPS33 Counts`; the heading `For discussion` with the text `VALPS33 points for the committee.` in a marked slot and the line `Left empty for the author.`; the raw texts `{{totals.total}}` and `::to-write` are not on screen |
| 9 | Click on the sentence of the Summary and type `zzz` | Nothing is inserted; `zzz` is not on the page |
| 10 | Send `Add one more report people can make from this playbook, titled VALPS33 Second: a short summary with the numbers of the analysis and a section called For discussion left for the author to write.` Poll `curl -s "${H[@]}" $T/playbook-drafts/D` up to 600 s until `pieces` has two entries of kind `report` | `pieces` has five entries: the Guide, A and two reports. Once the turn has ended, without a reload, the strip shows a second piece with `Report` |
| 11 | Press the new report in the strip | The line `Each section says where its content comes from. Numbers always come from an analysis.` shows, with at least one section heading under it |
| 12 | Note the `pieces` of `curl -s "${H[@]}" $T/playbook-drafts/D` as P. Send `Remove the analysis VALPS33 Counts from this playbook. Leave the reports as they are.` and wait for the turn to end; then `curl -s "${H[@]}" $T/playbook-drafts/D` | `pieces` equals P (same ids, same order); the strip still shows `VALPS33 Counts` |
| 13 | For each report id X in P: `curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D/pieces/report/X`. Then `curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D/pieces/analysis/A` | Every call answers 200; after the last, `pieces` has one entry of kind `guide`; `curl -s -o /dev/null -w '%{http_code}' "${H[@]}" $T/reports/pages/R` prints `200` (the report itself stays) |
| 14 | `curl -s -X POST "${H[@]}" $T/playbook-drafts/D/pieces -d '{"kind":"report","id":"R"}'` | 200; `pieces` is the Guide, then `{ kind: "analysis", id: A }`, then `{ kind: "report", id: R }` (the analysis came back with its report) |
| 15 | `curl -s "${H[@]}" $T/playbooks/tests-pending-at-discharge` | 200 with `reports` an empty list |
| 16 | `curl -s -X POST http://localhost:5760/mcp -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"valps33","version":"1"}}}' -D /tmp/valps33-h.txt -o /dev/null`; read the `Mcp-Session-Id` header from `/tmp/valps33-h.txt` as SID (it may be absent); then the same request with the body `{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}` and, when SID exists, `-H "Mcp-Session-Id: SID"`, piped to `grep -o 'titration_read_playbook_report' \| head -1` | Prints `titration_read_playbook_report` |
| 17 | Offline: `dotnet test services/titration/Titration.Tests -nologo --filter "FullyQualifiedName~PlaybookFormat\|FullyQualifiedName~PlaybookContent\|FullyQualifiedName~PlaybookShipping" 2>&1 \| grep -E 'Passed!\|Failed!' \| tail -3` | Only `Passed!` lines, no `Failed!` |
| 18 | Offline: `grep -rlE "reports" services/titration/Titration.Tests/Playbooks/PlaybookFormatTests.cs services/titration/Titration.Tests/Playbooks/PlaybookContentTests.cs \| wc -l` | `1` or more |
| 19 | Offline: `grep -c "reports" .agents/skills/playbook-authoring/SKILL.md`, `ls .agents/skills/playbook-authoring/template/reports/*/report.md`, `grep -c "reports" .agents/skills/playbook-authoring/template/playbook.json`, `grep -ci "report" services/titration/playbooks/README.md`, `grep -c "reports" docs/decisions/0038-playbooks-as-files-in-titration.md` | Each count is `1` or more and the `ls` prints one path |
| 20 | Offline: `ls -d services/titration/playbooks/*/reports 2>/dev/null \| wc -l` and `ls -d services/titration/playbooks/*/ \| wc -l` | `0` and `6` (the six native playbooks are there, none with a report) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D
for X in $(curl -s "${H[@]}" "$T/reports/pages?conversationId=K" | python3 -c 'import json,sys; d=json.load(sys.stdin); print(" ".join(r["id"] for r in (d if isinstance(d, list) else d.get("items", d.get("reports", [])))))'); do curl -s -X DELETE "${H[@]}" $T/reports/pages/$X; done
curl -s -X DELETE "${H[@]}" $T/analyses/A
curl -s -X DELETE "${H[@]}" $T/analyses/U
rm -f /tmp/valps33-h.txt
```

Then, in `http://localhost:5774/conversations`, select the conversation K (the one whose first message holds `VALPS33`) and delete it.
