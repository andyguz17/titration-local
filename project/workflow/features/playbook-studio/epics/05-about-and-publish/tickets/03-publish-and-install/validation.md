# Validation 03 · Publish, installed in the same step

Feature: `playbook-studio` · Epic: `05-about-and-publish` · Ticket: `03-publish-and-install`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`, `curl -s -o /dev/null -w '%{http_code}' http://localhost:3600/health` prints `200` and `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5762/playbooks` prints `200`.

## Preconditions

- The local Organization is `northgate-health`, shown as "Northgate Health"; its loaded data holds laboratory reports. No analysis is seeded: this validation makes its own Conversation, analysis and draft by asking, names the playbook with a timestamp, and removes what can be removed.
- This validation uses the model. The Assistant decides by itself how to answer; no step checks the wording of its sentences, only texts the product writes and stored fields. When the Assistant ends the turn of step 4 in text without opening an analysis, steps 3 to 5 may be repeated once in a new Conversation; a second answer without an analysis is a fail.
- Waiting is always "wait until the page shows X" or "until the request answers Y", for as long as the Assistant is still working (the Conversation shows it thinking or working); no number of seconds is a pass condition. "The turn has ended" means the message box accepts a new message. Send a message with Enter once; never click the send button afterwards (while a turn runs it is Stop).
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- Run every command in one shell session. Type this preamble once, then `echo "$N | $QN"` and keep both texts for the browser steps:

```sh
T=http://localhost:5762
W=/home/andres/Helios/titration/.claude/worktrees/playbook-studio
TS=$(date +%s); N="Validation 05-03 $TS"; QN="Validation 05-03 $TS question?"
H=(-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'); X=(-H 'X-Organization-Id: other-organization' -H 'Content-Type: application/json')
field() { python3 -c "import json,sys; d=json.load(sys.stdin); print($1)"; }
listed() { curl -s "$T/playbooks$2" "${1}" -H 'Content-Type: application/json' | python3 -c "import json,sys; d=json.load(sys.stdin); print([(p['state'], p['version'], p['madeBy']) for p in d['items'] if p['name']=='$N'])"; }
open() { curl -s $T/playbook-drafts/$D "${H[@]}" | field "d['openQuestions']"; }
```

`listed` takes the Organization header as its first argument, for example `listed '-HX-Organization-Id: northgate-health' ''`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | A draft with no piece: `DE=$(curl -s -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"val-05-03-empty-'$TS'"}' \| field "d['id']"); curl -s -w ' %{http_code}\n' -X POST $T/playbook-drafts/$DE/publish "${H[@]}"` | Ends in ` 409`; the body has `"code":"no_analysis"` |
| 2 | `curl -s $T/playbook-drafts/$DE/publish-checks "${H[@]}" \| field "d['ready'], [b['code'] for b in d['blocks']]"; curl -s $T/playbook-drafts/$DE "${H[@]}" \| field "d['status']"` | `False` and a list whose first code is `no_analysis` (an empty draft has no Guide either, so `no_guide` follows it); then `draft` |
| 3 | In the browser, open `http://localhost:5774/`, type `Count our laboratory reports by status and show the result as an analysis.` into the text box and press Enter | The address becomes `/conversations/<id>`. Keep the id: `C=<id>` in the shell |
| 4 | Wait until the region named "Analysis" shows a header with a line starting "Analysis ·", then until the turn has ended | The line reads "Analysis · draft, not saved yet · made by the Assistant, no playbook" |
| 5 | Press "Save as playbook" | The line under the message box reads "You are making a playbook. Nothing is published until you choose Publish."; the panel's subtitle reads "Playbook · draft, not published"; a button "Publish" is in the panel's header |
| 6 | `D=$(curl -s $T/conversations/$C/playbook-draft "${H[@]}" \| field "d['id']"); curl -s -w ' %{http_code}\n' -o /dev/null -X PATCH $T/playbook-drafts/$D/about "${H[@]}" -d '{"name":"'"$N"'","topic":"Validation","purpose":"Checks that a playbook made in the studio can be published.","questions":["'"$QN"'"]}'; curl -s $T/playbook-drafts/$D "${H[@]}" \| field "d['name'], d['status'], [p['kind'] for p in d['pieces']]"; curl -s -w ' %{http_code}\n' -X POST $T/playbook-drafts/$D/publish "${H[@]}"; curl -s $T/playbook-drafts/$D/publish-checks "${H[@]}" \| field "d['ready'], [b['code'] for b in d['blocks']]"` | ` 200`; then the name N, `draft`, and a list that holds `analysis`; then the publish ends in ` 409` with `"code":"no_guide"` (the Guide was not asked for yet); then `False` and a list that holds `no_guide` and does not hold `no_analysis` |
| 7 | In the Conversation, type `Write the Guide for this playbook.` and press Enter; wait until the turn has ended; then `curl -s $T/playbook-drafts/$D/guide "${H[@]}" \| field "d['drafted']"` | The turn ended; the line under the message box is still there; `True` |
| 8 | `open` | A number, 0 or more. Keep it as O |
| 9 | Only when O is 1 or more (otherwise write "skipped, no open question" and go on): `curl -s -w ' %{http_code}\n' -X POST $T/playbook-drafts/$D/publish "${H[@]}"`; then evaluate once in the page: `[...document.querySelectorAll('button')].filter(b => b.textContent.trim() === 'Publish').map(b => [b.disabled \|\| b.getAttribute('aria-disabled') === 'true', b.title])` | The request ends in ` 409` with `"code":"open_questions"`; the evaluation answers one entry, `true` and a title that reads "1 question for you is still open in the Guide" when O is 1, "O questions for you are still open in the Guide" otherwise |
| 10 | Only when O is 1 or more: press the tab "About" and read above "Name" | "Publish is off: 1 question for you is still open in the Guide" with "Answer it in the conversation, or tell the Assistant it does not apply." when O is 1; "Publish is off: O questions for you are still open in the Guide" otherwise; a link "Go to the Guide" |
| 11 | Repeat while `open` prints more than 0, at most five times: type `None of the open questions apply, drop them` in the Conversation, press Enter, wait until the turn has ended, run `open` | `open` prints `0` (after no round when O was 0) |
| 12 | `curl -s $T/playbook-drafts/$D/publish-checks "${H[@]}" \| field "d['ready'], d['blocks']"` | `True []` |
| 13 | Press the tab "About"; read above "Name"; evaluate once in the page the expression of step 9 | No text starting "Publish is off"; the evaluation answers one entry with `false` and an empty title |
| 14 | Press "Publish" and wait until the Conversation shows a text starting "Published for" | No dialog asked anything. The Conversation shows "Published for Northgate Health and installed · version 1.0.0" and a link "See it in Playbooks" |
| 15 | Read the panel and the message box | The subtitle reads "Playbook · version 1.0.0 · published for Northgate Health"; the word "Installed" shows where Publish was and there is no button "Publish"; there is no bin (no control to discard) in the header; Close and the tabs Page, Try it, About, Source are there; the text "You are making a playbook. Nothing is published until you choose Publish." is not on the page; the text "Could not publish" is not on the page |
| 16 | `curl -s $T/playbook-drafts/$D "${H[@]}" \| field "d['status'], d['version'], bool(d['playbookId']), bool(d['publishedAt'])"; P=$(curl -s $T/playbook-drafts/$D "${H[@]}" \| field "d['playbookId']"); echo $P` | `published 1.0.0 True True`; then an id in lower case with hyphens |
| 17 | `listed '-HX-Organization-Id: northgate-health' ''; listed '-HX-Organization-Id: northgate-health' '?fresh=true'` | `[('installed', '1.0.0', 'Northgate Health')]` twice |
| 18 | `curl -s $T/playbooks/installed "${H[@]}" \| field "[(p['version'], p['questions']) for p in d['items'] if p['id']=='$P']"` | One entry: `1.0.0` and a list that holds QN |
| 19 | `curl -s $T/playbooks/$P "${H[@]}" \| field "d['state'], d['name'], d['topic'], d['missingCount'], [r['state'] for r in d['requirements']], sorted(set(p['kind'] for p in d['pieces']))"` | `installed`, the name N, `Validation`, `0`, a list where every entry is `available`, and kinds that hold `analysis` and `guide` |
| 20 | `G=$(curl -s $T/playbooks/$P/guide "${H[@]}"); echo "$G" \| field "d['version'], len(d['guide'].strip()) > 0, len(d['analyses'])"; AN=$(echo "$G" \| field "d['analyses'][0]['name']"); curl -s -o /dev/null -w '%{http_code}\n' $T/playbooks/$P/analyses/$AN/page "${H[@]}"` | `1.0.0 True` and a number 1 or more; then `200` |
| 21 | `listed '-HX-Organization-Id: other-organization' ''; curl -s $T/playbooks/installed "${X[@]}" \| field "[p['id'] for p in d['items'] if p['id']=='$P']"; curl -s -o /dev/null -w '%{http_code}\n' $T/playbooks/$P "${X[@]}"; curl -s -o /dev/null -w '%{http_code}\n' $T/playbooks/$P/guide "${X[@]}"` | Every call with the other Organization ends in `400` with code `invalid_organization`: this stack configures one Organization only, and an unknown one is refused before anything is read (isolation between Organizations is covered by the persistence tests). |
| 22 | `curl -s $T/playbook-drafts "${H[@]}" \| python3 -c "import json,sys; d=json.load(sys.stdin); d=d['items'] if isinstance(d,dict) else d; print([x['id'] for x in d if x['id']=='$D'])"` | `[]` (a published draft is no longer among the drafts) |
| 23 | `curl -s $T/analyses/views "${H[@]}" \| field "len([v['name'] for v in d['items'] if v['name'].startswith('$P'.replace('-','_') + '_')]) >= 1"` | `True` when the analysis reads a view (the playbook's views were made under its prefix, as for a native playbook); `False` is a match only if step 19 printed an empty list of requirements |
| 24 | `curl -s -w ' %{http_code}\n' -X POST $T/playbook-drafts/$D/publish "${H[@]}"` | Ends in ` 409`; the body has `"code":"draft_published"` |
| 25 | Reload `http://localhost:5774/conversations/C` (C of step 3) and wait until the panel shows | The line "Published for Northgate Health and installed · version 1.0.0" is in the Conversation exactly once with "See it in Playbooks"; the subtitle and "Installed" are as in step 15; no line under the message box about making a playbook |
| 26 | Press the tab "About" | The name N and the question QN show; pressing the name opens no text box; there is no "Add a question" |
| 27 | Press "See it in Playbooks" | The address becomes `http://localhost:5774/playbooks/P` (P of step 16); the detail's title is N; it shows a button "Remove" and the question QN; the row N in the list is tagged "Installed", its line under the name starts with `Validation`, and no row N is tagged "Draft" |
| 28 | Press the filter "Drafts" | No row named N |
| 29 | `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbooks/$P/install "${H[@]}"; listed '-HX-Organization-Id: northgate-health' ''; curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/playbooks/$P/install "${H[@]}"; listed '-HX-Organization-Id: northgate-health' ''` | `204`; `[('ready', '1.0.0', 'Northgate Health')]`; `200`; `[('installed', '1.0.0', 'Northgate Health')]` |
| 30 | `curl -s $T/openapi/v1.json \| python3 -c "import sys; t=sys.stdin.read(); print('PublishPlaybookDraft' in t, 'GetPlaybookDraftPublishChecks' in t)"` | `True True` |
| 31 | `cd $W && PRE pnpm --filter @titration/web exec vitest run src/shell/PlaybookStudioPublish.test.tsx --reporter=verbose` | Exit code 0, no failed test. The output lists as passed: "disables Publish and says one question is still open", "disables Publish while an analysis does not run and shows the note on the piece", "disables Publish while the playbook has no analysis", "disables Publish while the Guide is not written yet", "shows the published form after Publish", "says published and not installed when the data is missing something", "shows Could not publish and keeps the draft after a failure", "publishes again from Try again and clears the note", "reads the checks again after a refusal by a gate" |
| 32 | `cd $W && PRE pnpm --filter @titration/assistant exec vitest run -t "says nothing of the studio once the draft is published" --reporter=verbose` | Exit code 0, no failed test; the output lists "says nothing of the studio once the draft is published" as passed |
| 33 | `cd $W/services/titration && PRE dotnet test --filter "FullyQualifiedName~PublishPlaybookDraft\|FullyQualifiedName~OrganizationPlaybookCatalog" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | One `Passed!` line whose `Total:` is 12 or more, no `Failed!`, no `No test matches` |

Steps 31 to 33 are offline. They prove what a healthy stack cannot show: a piece that does not run (`piece_does_not_run` and its note), `name_taken` at publish, a requirement the data does not meet (published, not installed), the failure note and Try again, an install that fails half way leaving nothing, two publishes at once, the stored queries of ADR 0040, another Organization on every catalog route, and the turn context after Publish. Step 33 builds the .NET solution and starts its own throwaway containers (Docker must be running): the orchestrator does not run it beside another validation that builds the .NET solution. It may take up to ten minutes; it has timed out only after that.

Acceptance covered: 1 by steps 1 and 2; 2 by step 6 (`no_guide`), steps 9 and 10 (when the Guide had a question) and step 31; 3, 4, 10, 11 and 12 by steps 31 and 33; 5 by steps 13 to 15 and 25; 6 by steps 16 to 20 and 22; 7 by step 21; 8 by steps 23 and 33; 9 by step 29; 13 by steps 24 and 32; 14 by steps 27, 28 and 30.

## Pass

Every step's "Expect" matched (with at most one repeat of steps 3 to 5 as Preconditions allow; a skipped step 9 or 10 is a match).

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. For step 4, say whether the Assistant ended without an analysis on both tries. For step 11, give the last number `open` printed.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Run it also after a failed step. The published playbook stays in the Organization's catalog, not installed: deleting a published playbook is not part of this feature. Its name carries this run's timestamp, so a later run never meets it as a taken name.

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbooks/$P/install "${H[@]}"
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbook-drafts/$DE "${H[@]}"
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbook-drafts/$D "${H[@]}"
curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["'$C'"]}'
```

Any answer to the third line is fine (the draft is published). Then, in `http://localhost:5774/conversations`, select the Conversation C (and the one of a repeat of step 3) and delete it.


## Added after the manual validation (run these too)

| # | Do | Expect |
|---|---|---|
| A1 | On a draft with one analysis and a written Guide with no open question, set the purpose empty: `curl -s -o /dev/null -w '%{http_code}\n' -X PATCH $T/playbook-drafts/<id>/about "${H[@]}" -d '{"purpose":""}'` (if it is refused, make a new draft and never write its purpose), then `curl -s $T/playbook-drafts/<id>/publish-checks "${H[@]}"` and `curl -s -w ' %{http_code}\n' -X POST $T/playbook-drafts/<id>/publish "${H[@]}"` | The checks hold `no_purpose`; the publish ends in ` 409` with `"code":"no_purpose"`, never 422 |
| A2 | Open that draft's About in the browser | Publish is disabled and its title is `What it is for is empty`; the note reads `Publish is off: what the playbook is for is not written yet` / `Write it in About, or ask the Assistant.` |
| A3 | Write a purpose in About and remove every question it answers (or use a draft with a purpose and no question); read publish-checks and About again | The checks hold `no_questions` and not `no_purpose`; Publish is disabled with the title `No question it answers yet`; the note reads `Publish is off: the playbook lists no question it answers` / `Add one in About, or ask the Assistant.` |
| A4 | Add one question in About | Publish is enabled and its title is empty |
