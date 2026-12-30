# Validation 02 · The Guide in the draft and its tools

Feature: `playbook-studio` · Epic: `04-guide-and-source` · Ticket: `02-guide-store-and-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

MCP is at http://localhost:5760. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5760/health` prints `200`.

Offline steps (19 to 21) run in `/home/andres/Helios/titration/.claude/worktrees/playbook-studio` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

Shell preamble (typed once per shell):

```sh
T=http://localhost:5762; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
G() { curl -s "${H[@]}" $T/playbook-drafts/$1/guide; }
```

How to read and wait:

- Send a message by typing it in the composer named `Message to the Assistant` and pressing Enter once. Never click the send button afterwards: while a turn runs it is Stop.
- "The turn has ended" means the composer's placeholder reads `Ask a follow-up` again. Wait for it by condition, up to 600 s; never a fixed sleep.
- "Poll" means repeat the request every 2 seconds until the condition holds, for at most the time the step gives.
- Read JSON answers with `python3 -c` or `jq`; the Expect column names fields of the answer.

## Preconditions

- Conversation K1 (a real one): open `http://localhost:5774`, send `Reply with the single word ready. VALPS42 one.`, wait for the turn to end, read K1 from the address `/conversations/K1`.
- Conversation K2 the same way, in a new visit to `http://localhost:5774`, with `Reply with the single word ready. VALPS42 two.`
- Analysis A in K2, with literal rows:
  1. `curl -s -X POST "${H[@]}" $T/analyses/pages -d '{"title":"VALPS42 Pending tests","conversationId":"K2","origin":{"kind":"assistant"}}'` → 201, note `id` as A.
  2. `curl -s -X PUT "${H[@]}" $T/analyses/A/calculations/pending_by_test -d '{"language":"sql","code":"select '"'"'Blood culture'"'"' as test, 612 as pending union all select '"'"'HbA1c'"'"', 301","parameters":[],"reads":[]}'` → 200.
  3. `curl -s -X POST "${H[@]}" $T/analyses/A/calculations/pending_by_test/results -d '{"parameters":{}}'`; poll `curl -s "${H[@]}" $T/analyses/A/calculation-results` up to 120 s until its status is `ok`.
  4. `curl -s -X PUT "${H[@]}" $T/analyses/A/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALPS42 Pending tests\"><Stat label=\"Blood culture, pending at discharge\" value=\"612\" /><Stat label=\"HbA1c, pending at discharge\" value=\"301\" /></AnalysisPage>;\n}\n","change":"First draft"}'` → 200.
- Draft D1 (no pieces): `curl -s -X POST "${H[@]}" $T/playbook-drafts -d '{"conversationId":"K1"}'` → 201, note `id` as D1.
- Draft D2 (from the analysis): `curl -s -X POST "${H[@]}" $T/playbook-drafts -d '{"conversationId":"K2","analysisId":"A"}'` → 201, note `id` as D2.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `G D1` and `curl -s "${H[@]}" $T/playbook-drafts/D1` | The Guide: `drafted` false, `sections` empty, `questions` empty, `openQuestions` 0. The draft: `openQuestions` 0 |
| 2 | `curl -s -X PUT "${H[@]}" -H 'X-Turn-Id: valps42-t1' $T/playbook-drafts/D1/guide -d '{"sections":[{"key":"when-to-use","entries":[{"id":"which-tests","text":"Which tests are most often still pending at discharge?"}]},{"key":"definitions","entries":[{"id":"pending-test","term":"Pending test","text":"Ordered during the stay, with no final result at discharge."},{"id":"cancelled-orders","term":"Cancelled orders","text":"I left them out.","question":"Should they count as pending?"},{"id":"panels","term":"Panels","text":"I counted every component.","question":"Is a panel one test or several?"}]}]}'` | 200; `drafted` true; `sections` has five entries whose `key` are, in order, `when-to-use`, `definitions`, `how-to-read`, `not-covered`, `examples` and whose `title` are `When to use it`, `Definitions`, `How to read the result`, `What it does not cover`, `Examples`; `openQuestions` 2 |
| 3 | `G D1` | No entry has `changed` true. `definitions` has `status` `waits_for_expert`, `openQuestions` 2 and three entries; `cancelled-orders` and `panels` each carry a `question` with state `open`; `pending-test` has `question` null. `when-to-use` has `status` `from_pieces`. `how-to-read`, `not-covered` and `examples` have no entries. `questions` has two entries, both `open`; note the id of the one on `cancelled-orders` as Q1 and the one on `panels` as Q2 |
| 4 | `curl -s "${H[@]}" $T/playbook-drafts/D1` | `openQuestions` 2 |
| 5 | `curl -s -X PUT "${H[@]}" -H 'X-Turn-Id: valps42-t1' $T/playbook-drafts/D1/guide -d '{"sections":[{"key":"definitions","entries":[{"id":"pending-test","term":"Pending test","text":"Ordered during the stay, with no final result at discharge."}]}]}'`, then `G D1` | 409 with `code` `open_question_lost`; the Guide is as in step 3 (three entries in `definitions`, two open questions) |
| 6 | `curl -s -X POST "${H[@]}" -H 'X-Turn-Id: valps42-t2' $T/playbook-drafts/D1/guide/questions/Q1/answer -d '{"outcome":"answered","term":"Left out","text":"Cancelled orders, and tests ordered after discharge."}'` | 200; the entry `cancelled-orders` has `term` `Left out`, the new text, `changed` true and `question` null; in `questions`, Q1 has state `answered`; `openQuestions` 1; `definitions` still has `status` `waits_for_expert`; no other entry is `changed` |
| 7 | `curl -s -X POST "${H[@]}" -H 'X-Turn-Id: valps42-t2' $T/playbook-drafts/D1/guide/questions/Q2/answer -d '{"outcome":"dropped"}'` | 200; the entry `panels` has `question` null and its text unchanged; Q2 has state `dropped`; `openQuestions` 0; `definitions` has `status` `answered_by_expert`; the entry `cancelled-orders` is still `changed` true |
| 8 | `curl -s "${H[@]}" $T/playbook-drafts/D1` | `openQuestions` 0 |
| 9 | `curl -s -X POST "${H[@]}" $T/playbook-drafts/D1/guide/questions/Q1/answer -d '{"outcome":"dropped"}'` and `curl -s -X POST "${H[@]}" $T/playbook-drafts/D1/guide/questions/valps42-none/answer -d '{"outcome":"dropped"}'` | 409 with `code` `question_not_open`; 404 with `code` `question_not_found` |
| 10 | `curl -s -X POST "${H[@]}" $T/playbook-drafts/D1/guide/questions/Q1/answer -d '{"outcome":"answered"}'` and `curl -s -X PUT "${H[@]}" $T/playbook-drafts/D1/guide -d '{"sections":[{"key":"valps42-unknown","entries":[]}]}'` | Each answers 400 or 409 (never 200), and `G D1` is as after step 7 |
| 11 | `curl -s -X PUT "${H[@]}" -H 'X-Turn-Id: valps42-t3' $T/playbook-drafts/D1/guide -d '{"sections":[{"key":"not-covered","entries":[{"id":"why-pending","text":"Why a test was still pending, and who ordered it."}]}]}'`, then `G D1` | 200; the entry `why-pending` is `changed` true; `cancelled-orders` is `changed` false (the marks of the earlier turn are cleared); `definitions` still has its three entries; `not-covered` has `status` `from_pieces` |
| 12 | Save the MCP tool list: `curl -s -X POST http://localhost:5760/mcp -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"valps42","version":"1"}}}' -D /tmp/valps42-h.txt -o /dev/null`; read the `Mcp-Session-Id` header from `/tmp/valps42-h.txt` as SID (it may be absent); then the same request with the body `{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}` and, when SID exists, `-H "Mcp-Session-Id: SID"`, piped to `grep -o 'titration_write_playbook_guide\|titration_answer_guide_question' \| sort -u` | Two lines: `titration_answer_guide_question` and `titration_write_playbook_guide` |
| 13 | `G D2` | `drafted` false |
| 14 | Open `http://localhost:5774/conversations/K2?playbook=D2`, send `Now write the guide`. Poll `G D2` up to 600 s until `drafted` is true; then wait for the turn to end | `drafted` true; five sections with the keys and titles of step 2, in that order; `when-to-use` has at least one entry; every `status` is one of `from_pieces`, `waits_for_expert`, `answered_by_expert`; no entry is `changed`; `openQuestions` equals the number of entries of `questions` with state `open` |
| 15 | `curl -s "${H[@]}" $T/playbook-drafts/D2` | `openQuestions` equals the Guide's `openQuestions` of step 14 |
| 16 | Only when the `openQuestions` of step 14 is 0: send `Add an entry about cancelled orders to the Definitions of the Guide and mark on it one question for me: should cancelled orders count as pending?` and poll `G D2` up to 600 s until `openQuestions` is 1 or more; wait for the turn to end | `openQuestions` is 1 or more (also true with no message when step 14 already had one) |
| 17 | From `G D2` note the first question with state `open`: its `id` as Q, its `text` as QT, and the Guide's `openQuestions` as N. Send `My answer to your question "QT": no. Record my answer in the Guide.` (with QT replaced by the text). Poll `G D2` up to 600 s until the state of Q is not `open`; wait for the turn to end | The state of Q is `answered` or `dropped`; the entry it was on has `question` null or another question (not Q); `openQuestions` equals the number of `questions` with state `open`, and that number is N minus 1 unless a new question was opened in the same turn (then the list `questions` is longer than before) |
| 18 | `curl -s "${H[@]}" $T/playbook-drafts/D2` | `openQuestions` equals the Guide's `openQuestions` after step 17; `pieces` still holds the analysis A |
| 19 | Offline: `dotnet test services/titration/Titration.Tests -nologo --filter "FullyQualifiedName~Guide" 2>&1 \| grep -E 'Passed!\|Failed!' \| tail -3` | Only `Passed!` lines, no `Failed!` |
| 20 | Offline: `pnpm --filter @titration/mcp test 2>&1 \| grep -E 'Passed!\|Failed!' \| tail -3` and `pnpm --filter @titration/assistant test` | Only `Passed!` lines; the second exits 0 |
| 21 | Offline: `grep -c "titration_write_playbook_guide\|titration_answer_guide_question" services/mcp/README.md` and `grep -rl "titration_answer_guide_question" services/assistant/.agent \| wc -l` | Each `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D1
curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D2
curl -s -X DELETE "${H[@]}" $T/analyses/A
rm -f /tmp/valps42-h.txt
```

Then, in `http://localhost:5774/conversations`, select the two conversations whose first message holds `VALPS42` and delete them.
