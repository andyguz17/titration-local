# Validation 02 · The About view

Feature: `playbook-studio` · Epic: `05-about-and-publish` · Ticket: `02-about-view`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5762/playbooks` prints `200`.

## Preconditions

- The local Organization is `northgate-health`, shown as "Northgate Health". The catalog holds the native playbook named "Lab Reports by Status". No analysis is seeded: this validation makes its own Conversations, view, analysis and drafts and removes what can be removed.
- Waiting is always "wait until the page shows X", for as long as the page is still loading or the Assistant is still working; no number of seconds is a pass condition. Send a message with Enter once; never click the send button afterwards (while a turn runs it is Stop).
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- Run every command in one shell session. Type this preamble once:

```sh
T=http://localhost:5762
W=/home/andres/Helios/titration/.claude/worktrees/playbook-studio
TS=$(date +%s); VR=val0502r_$TS; N1="Validation 05-02 $TS"; N2="Validation 05-02 $TS renamed"; QN="Validation 05-02 $TS question?"
H=(-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'); X=(-H 'X-Organization-Id: other-organization' -H 'Content-Type: application/json')
field() { python3 -c "import json,sys; d=json.load(sys.stdin); print($1)"; }
```

- Fixture, in this order ("poll" means repeat every second until no status is `queued` or `running`):
  - F1, two real Conversations (the page needs them): open `http://localhost:5774`, send `Reply with the single word ready.`, wait until the message box accepts a new message, read the id from the address `/conversations/<id>` and keep it as `K1=<id>`. Open `http://localhost:5774` again, do the same and keep the second id as `K2=<id>`.
  - F2, a view: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/views "${H[@]}" -H "Idempotency-Key: $VR" -d '{"definition":{"resourceType":"ViewDefinition","name":"'$VR'","description":"One row per report: its status and when it was issued","resource":"DiagnosticReport","select":[{"column":[{"name":"report_id","path":"id","type":"id","description":"The report id of the row"},{"name":"status","path":"status","type":"code","description":"The status of the row"},{"name":"issued_at","path":"issued","type":"instant","description":"The issued at of the row"}]}]}}'` ends with `201`.
  - F3, the analysis in K1: `A=$(curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"'"$N1"' analysis","conversationId":"'$K1'","origin":{"kind":"assistant"}}' | field "d['id']")`.
  - F4: `curl -s -o /dev/null -w '%{http_code}\n' -X PUT $T/analyses/$A/calculations/by_status "${H[@]}" -d '{"language":"sql","code":"select status, count(*) as n from '$VR' group by status order by n desc","parameters":[],"reads":[]}'` prints `200`.
  - F5: `Q=$(curl -s -X POST $T/analyses/$A/calculations/by_status/results "${H[@]}" -d '{"parameters":{}}' | field "d['id']")`; poll `curl -s "$T/analyses/$A/calculation-results?ids=$Q" "${H[@]}"` until its `status` is `ok`.
  - F6: `curl -s -o /dev/null -w '%{http_code}\n' -X PUT $T/analyses/$A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"Validation 05-02\"><Stat label=\"Total\" value=\"1\" /></AnalysisPage>;\n}\n","change":"First draft"}'` prints `200`.
  - F7, the draft with the analysis: `DR=$(curl -s -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"'$K1'","analysisId":"'$A'"}' | field "d['id']")`.
  - F8, a draft with no piece, in K2: `DE=$(curl -s -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"'$K2'"}' | field "d['id']")`.
  - F9, a known name and purpose: `curl -s -w '\n%{http_code}\n' -X PATCH $T/playbook-drafts/$DR/about "${H[@]}" -d '{"name":"'"$N1"'","purpose":"Counts the laboratory reports by status."}'` ends with `200`.
  - Print the values the browser steps need: `echo "$K1 $K2 $DR $DE | $N1 | $N2 | $QN"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $T/playbook-drafts/$DR/about "${H[@]}" \| field "d['name'], d['purpose'], d['questions'], d['choices'], 'topic' in d"` | The name N1, `Counts the laboratory reports by status.`, `[]`, `[]`, `True` |
| 2 | Open `http://localhost:5774/conversations/K1?playbook=DR` (K1 and DR as printed) and wait until the panel on the right shows the tabs Page, Try it, About and Source | The panel's header reads N1 and "Playbook · draft, not published" |
| 3 | Press the tab "About" and read the view from top to bottom | The address now holds `view=about`.  These titles in this order: "Name", "What it is for", "What is inside", "Questions it answers", "Choices people get", "What it needs from the data", "Who can install it". Under Name the text N1; under What it is for "Counts the laboratory reports by status." |
| 4 | Read the hints | "The guide is always there. Analyses and reports are optional."; "The Assistant uses this playbook when someone asks one of these, in their own words."; "Shown at the top of the page."; "Worked out from the page. Anyone installing it sees this list checked against their own data."; "A playbook made here is for this Organization." |
| 5 | Read "What is inside" | A line "Guide for the Assistant" with "Always · when to use it, definitions, how to read the result", and a line with the analysis's name ("N1 analysis") with "Analysis" |
| 6 | Read "What it needs from the data" | Exactly one line; it reads a label in plain words and "Northgate Health has it" |
| 7 | Read "Who can install it" and evaluate once in the page: `document.body.innerText.includes('Everyone on Titration')` | The field reads "Northgate Health" as plain text with no button, switch or option in it; the evaluation answers `false` |
| 8 | Read the top of the view, above "Name" | "Publish is off: the Guide is not written yet" and "Ask the Assistant for the Guide." (the Guide of this draft was never asked for); there is no "Go to the Guide" and no other text starting "Publish is off" |
| 9 | Press the text N1 under "Name" | A text box labelled "Name" holds N1; no dialog opened |
| 10 | Clear the box, type N2 and press Enter | The box is gone; the field reads N2 and the panel's header reads N2 |
| 11 | `curl -s $T/playbook-drafts/$DR "${H[@]}" \| field "d['name'], d['status']"` | N2 and `draft` |
| 12 | Press the text N2 under "Name", clear the box, type `Lab Reports by Status` and press Enter | The box stays open holding `Lab Reports by Status`; under it the text "A playbook with this name already exists. Choose another name."; the panel's header still reads N2 |
| 13 | `curl -s $T/playbook-drafts/$DR "${H[@]}" \| field "d['name']"` | N2 |
| 14 | Press Escape | The box is gone, the field reads N2 and the text of step 12 is gone |
| 15 | Press "Add a question" | An empty text box labelled "Question 1", focused |
| 16 | Type QN and press Enter | The list under "Questions it answers" holds QN as text; "Add a question" is still under it |
| 17 | `curl -s $T/playbook-drafts/$DR/about "${H[@]}" \| field "d['questions']"` | A list with exactly QN |
| 18 | Reload the page (the address holds `view=about`) and wait for the panel | About shows without pressing the tab; the name N2 and the question QN are there |
| 19 | Press the text QN, clear the box and press Enter | The question is gone from the list |
| 20 | `curl -s $T/playbook-drafts/$DR/about "${H[@]}" \| field "d['questions']"` | `[]` |
| 21 | Open `http://localhost:5774/conversations/K2?playbook=DE&view=about` and wait for the panel | Above "Name": "Publish is off: the playbook has no analysis yet" and "Ask for an analysis in the conversation. It shows here as the first piece."; there is no "Go to the Guide". "What is inside" lists only "Guide for the Assistant"; under "What it needs from the data" there is no requirement line |
| 22 | `curl -s -w ' %{http_code}\n' -X PATCH $T/playbook-drafts/$DR/about "${H[@]}" -d '{"name":"Lab Reports by Status"}'` | Ends in ` 409`; the body has `name_taken` |
| 23 | `curl -s -w ' %{http_code}\n' -X PATCH $T/playbook-drafts/$DR/about "${H[@]}" -d '{"name":"   "}'` | Ends in ` 400`; the body has `invalid_about` |
| 24 | `curl -s -w ' %{http_code}\n' $T/playbook-drafts/$DR/about "${X[@]}"; curl -s -w ' %{http_code}\n' -X PATCH $T/playbook-drafts/$DR/about "${X[@]}" -d '{"purpose":"x"}'` | Every call with the other Organization ends in `400` with code `invalid_organization`: this stack configures one Organization only, and an unknown one is refused before anything is read (isolation between Organizations is covered by the persistence tests). |
| 25 | `curl -s $T/playbook-drafts/$DR/about "${H[@]}" \| field "d['name'], d['purpose']"` | N2 and `Counts the laboratory reports by status.` (steps 22 to 24 changed nothing) |
| 26 | `curl -s $T/openapi/v1.json \| python3 -c "import sys; t=sys.stdin.read(); print('GetPlaybookDraftAbout' in t, 'UpdatePlaybookDraftAbout' in t)"` | `True True` |
| 27 | `cd $W && PRE pnpm --filter @helios/ui exec vitest run src/components/about-field` | Exit code 0, no failed test, at least one test passed |
| 28 | `cd $W && PRE pnpm --filter @titration/web exec vitest run src/shell/PlaybookStudioAbout.test.tsx --reporter=verbose` | Exit code 0, no failed test. The output lists as passed: "shows the note for one open question with Go to the Guide", "shows the plural note for several open questions", "shows the note when the playbook has no analysis", "shows the note when the Guide is not written yet", "shows no note when nothing holds Publish", "keeps the box open and says the name is taken after 409 name_taken", "puts the earlier text back on Escape without a request", "says Not checked when the data could not be checked", "shows what is missing for a requirement that is not met" |
| 29 | `curl -s -w ' %{http_code}\n' -o /dev/null -X PATCH $T/playbook-drafts/$DR/about "${H[@]}" -d '{"topic":"Laboratory operations"}'; curl -s $T/playbook-drafts/$DR/about "${H[@]}" \| field "d['topic'], d['name']"` | ` 200`; then `Laboratory operations` and N2 (the topic is kept and nothing else changed) |
| 30 | Reload the page of step 18 and read About | No field titled "Topic" and the text `Laboratory operations` is not in the About view |
| 31 | `cd $W/services/mcp && PRE dotnet test Titration.Mcp.Tests --filter "FullyQualifiedName~PlaybookDraftAboutTool" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | One `Passed!` line whose `Total:` is 3 or more, no `Failed!`, no `No test matches` (the tool `titration_write_playbook_about` writes the name, purpose, topic and questions, answers `name_taken` and is among the tools offered) |
| 32 | `grep -c 'titration_write_playbook_about' $W/services/assistant/.agent/skills/product/playbook-studio/SKILL.md` | A number, 1 or more |

Step 31 builds .NET code: the orchestrator does not run it beside another validation that builds the .NET solution. Step 32 reads a knowledge file of the Assistant, which the validator is told to read here.

Step 28 is offline: a draft with an open question needs the Assistant's judgement to exist, and data that is missing or cannot be checked cannot be produced on a healthy stack, so the named component tests prove those states.

Acceptance covered: 1 by steps 3 to 5 and 7; 2 by step 6; 3 by steps 9 to 11, 14 and 18; 4 by steps 12, 13 and 22; 5 by steps 15 to 20; 6 by steps 8 and 21; 7 by step 28; 8 by steps 23, 24 and 26; 9 by steps 29, 31 and 32.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Run it also after a failed step. The view stays in the Organization's data: nothing in the product removes a view, and its name is unique to this run.

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbook-drafts/$DR "${H[@]}"
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbook-drafts/$DE "${H[@]}"
curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["'$K1'","'$K2'"]}'
```

Then, in `http://localhost:5774/conversations`, select the Conversations K1 and K2 and delete them.
