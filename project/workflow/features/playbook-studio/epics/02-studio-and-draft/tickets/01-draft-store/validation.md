# Validation 01 · The draft store

Feature: `playbook-studio` · Epic: `02-studio-and-draft` · Ticket: `01-draft-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5762/playbooks` prints `200`.

## Preconditions

Shell preamble for every command (typed once per shell):

```sh
T=http://localhost:5762; H=(-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'); X=(-H 'X-Organization-Id: other-organization' -H 'Content-Type: application/json')
```

- The conversation ids used here are `valps21-c1`, `valps21-c2`, `valps21-c3` and `valps21-none`; nothing else uses them. The service keeps a conversation by its id only, so none has to be created first.
- Analysis A, made by the Assistant, with a page: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALPS21 Pending tests","conversationId":"valps21-c2","origin":{"kind":"assistant"}}'` ends with `201`; note `id` as `A`. Then `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALPS21\"><Stat label=\"Total\" value=\"42\" /></AnalysisPage>;\n}\n","change":"First draft"}'` ends with `200`.
- The catalog before: `curl -s $T/playbooks "${H[@]}" | python3 -c "import json,sys;print(sorted(i['id'] for i in json.load(sys.stdin)['items']))"`; note the printed list as `CAT`.
- In the steps, `A`, `D1`, `D2` and `D3` are replaced by the ids noted.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}\n' -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"valps21-c1"}'` | Ends with `201`; `id` is a non-empty text, note it as `D1`; `conversationId` "valps21-c1"; `name` "New playbook"; `purpose` ""; `questions` []; `status` "draft"; `openQuestions` 0; `startedFrom` null; `pieces` has exactly one entry, with `kind` "guide", `id` "guide" and `name` "Guide for the Assistant" (it may carry `runs` too); `createdAt` and `updatedAt` are timestamps of today |
| 2 | `curl -s -w '\n%{http_code}\n' -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"valps21-c2","analysisId":"A"}'` | Ends with `201`; note `id` as `D2`; `name` "VALPS21 Pending tests"; `status` "draft"; `pieces` has 2 entries, the first with `kind` "guide", the second with `kind` "analysis", `id` A and `name` "VALPS21 Pending tests" (it may carry `runs` too); `startedFrom.analysisId` is A and `startedFrom.title` "VALPS21 Pending tests" |
| 3 | The request of step 1 again; then `curl -s -w '\n%{http_code}\n' -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"valps21-c2"}'` | Both end with `409`; `code` is "draft_exists" in both |
| 4 | `curl -s -w '\n%{http_code}\n' $T/playbook-drafts/D2 "${H[@]}"` and `curl -s -w '\n%{http_code}\n' $T/conversations/valps21-c2/playbook-draft "${H[@]}"` | Both end with `200` and answer the same `id` D2, `name`, `pieces` and `updatedAt` |
| 5 | `curl -s -w '\n%{http_code}\n' $T/conversations/valps21-none/playbook-draft "${H[@]}"` and `curl -s -w '\n%{http_code}\n' $T/playbook-drafts/valps21-no-such-draft "${H[@]}"` | Both end with `404`; `code` is "draft_not_found" in both |
| 6 | `curl -s $T/playbook-drafts "${H[@]}" \| python3 -c "import json,sys;i=[d['id'] for d in json.load(sys.stdin)['items']];print(i.index('D2') < i.index('D1'))"` (D1 and D2 replaced) | `True` (both are listed, the one changed last first) |
| 7 | `curl -s -w '\n%{http_code}\n' $T/playbook-drafts/D2 "${X[@]}"`; `curl -s -w '\n%{http_code}\n' $T/conversations/valps21-c2/playbook-draft "${X[@]}"`; `curl -s $T/playbook-drafts "${X[@]}"`; `curl -s -w '\n%{http_code}\n' -X DELETE $T/playbook-drafts/D2 "${X[@]}"` | Every call with the other Organization ends in `400` with code `invalid_organization`: this stack configures one Organization only, and an unknown one is refused before anything is read (isolation between Organizations is covered by the persistence tests). Then `curl -s -o /dev/null -w '%{http_code}' $T/playbook-drafts/D2 "${H[@]}"` still prints `200` |
| 8 | `curl -s -w '\n%{http_code}\n' -X POST $T/playbook-drafts "${X[@]}" -d '{"conversationId":"valps21-c3","analysisId":"A"}'`; then `curl -s -o /dev/null -w '%{http_code}' $T/conversations/valps21-c3/playbook-draft "${X[@]}"` | Every call with the other Organization ends in `400` with code `invalid_organization`: this stack configures one Organization only, and an unknown one is refused before anything is read (isolation between Organizations is covered by the persistence tests). |
| 9 | `curl -s -w '\n%{http_code}\n' -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"valps21-c3","analysisId":"valps21-no-such-analysis"}'`; `curl -s -w '\n%{http_code}\n' -X POST $T/playbook-drafts "${H[@]}" -d '{"analysisId":"A"}'`; then `curl -s -o /dev/null -w '%{http_code}' $T/conversations/valps21-c3/playbook-draft "${H[@]}"` | `404` with `code` "analysis-not-found"; `400` with `code` "invalid_body"; then `404` (nothing was stored) |
| 10 | `curl -s $T/playbooks "${H[@]}" \| python3 -c "import json,sys;print(sorted(i['id'] for i in json.load(sys.stdin)['items']))"`; then `curl -s -o /dev/null -w '%{http_code}' $T/playbooks/D2 "${H[@]}"` | The list equals `CAT` (the catalog did not change); then `404` |
| 11 | `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbook-drafts/D2 "${H[@]}"`; then `curl -s -o /dev/null -w '%{http_code}\n' $T/playbook-drafts/D2 "${H[@]}"`; `curl -s -o /dev/null -w '%{http_code}\n' $T/conversations/valps21-c2/playbook-draft "${H[@]}"`; `curl -s -o /dev/null -w '%{http_code}\n' $T/analyses/A "${H[@]}"`; `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbook-drafts/D2 "${H[@]}"` | `204`, `404`, `404`, `200` (the analysis is still there), `404` |
| 12 | `curl -s $T/playbook-drafts "${H[@]}" \| grep -c 'D2'` (D2 replaced by its id) | `0` |
| 13 | `curl -s -w '\n%{http_code}\n' -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"valps21-c2","analysisId":"A"}'` | Ends with `201` (the conversation can start again); note `id` as `D3`, different from D2 |
| 14 | `curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/playbook-drafts/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valps21-c2","valps21-none"]}'`; then `curl -s -o /dev/null -w '%{http_code}\n' $T/playbook-drafts/D3 "${H[@]}"`; `curl -s -o /dev/null -w '%{http_code}\n' $T/playbook-drafts/D1 "${H[@]}"`; `curl -s -o /dev/null -w '%{http_code}\n' $T/analyses/A "${H[@]}"` | A code of `200` or `204`; then `404` (the draft of that conversation is gone), `200` (the other draft stays), `200` |
| 15 | `curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/playbook-drafts/delete-by-conversation "${H[@]}" -d '{}'` | `400` |
| 16 | `curl -s $T/openapi/v1.json \| python3 -c "import sys; t=sys.stdin.read(); print(*[n in t for n in ['StartPlaybookDraft','GetPlaybookDraft','GetConversationPlaybookDraft','ListPlaybookDrafts','DiscardPlaybookDraft','DeleteConversationPlaybookDrafts','draft_exists']])"` | `True True True True True True True` |
| 17 | In `/home/andres/Helios/titration/.claude/worktrees/playbook-studio`: `grep -c '2026-12-09' docs/decisions/0038-playbooks-as-files-in-titration.md`; `grep -c 'where exactly is not decided' docs/decisions/0038-playbooks-as-files-in-titration.md`; `grep -c 'playbook-drafts' services/titration/README.md` | `1` or more; `0`; `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X POST $T/playbook-drafts/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valps21-c1","valps21-c2","valps21-c3"]}'
curl -s -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valps21-c2"]}'
curl -s -X DELETE $T/analyses/A "${H[@]}"
```
