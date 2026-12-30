# Validation 02 · Move a published playbook to another conversation

Feature: `playbook-edit-installed` · Epic: `02-edit-always-opens` · Ticket: `02-move-to-a-new-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3800/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `call` prints the status, then the value picked. <N> is the name of the playbook, printed by `new` after "playbook".
- `PB move new`; `PB move publish`; `PB move write 1 two`.
- `PB other new`; `PB other publish`. `PB fresh new`: never published.
- The new conversation is the text `{K}-new`; no Conversation has to exist for these steps.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PB move call GET /playbook-drafts/{D}/changes --pick "[i['sentence'] for i in d['items']]"` | `200`; a list, kept as CHANGES |
| 2 | `PB move call PUT /playbook-drafts/{D}/conversation '{"conversationId":"{K}-new"}' --pick "d['conversationId']=='{K}-new', len(d['pieces'])"` | `200`; `(True, 1)` |
| 3 | `PB move call GET /conversations/{K}-new/playbook-draft --pick "d['id']=='{D}'"`; `PB move call GET /conversations/{K}/playbook-draft --pick "d['code']"` | `200`, `True`; `404`, `draft_not_found` |
| 4 | `PB move call GET /playbooks/{P} --pick "d['conversationId']=='{K}-new'"` | `200`; `True` |
| 5 | `PB move call GET /playbook-drafts/{D}/changes --pick "[i['sentence'] for i in d['items']]"` | `200`; the same as CHANGES |
| 6 | `PB move call POST /analyses/pages '{"title":"Born later","conversationId":"{K}-new","origin":{"kind":"assistant"}}' --pick "'made'"`; `PB move show` | `201`, `made`; two analyses, the second `Born later` |
| 7 | `PB move call POST /analyses/pages/delete-by-conversation '{"conversationIds":["{K}"]}' --pick "'done'"`; `PB move show` | `204`, `done`; still two analyses |
| 8 | Run the command of step 2 again | `200`; `(True, 2)` |
| 9 | `PB other call PUT /playbook-drafts/{D}/conversation '{"conversationId":"C"}' --pick "d['code']"`, with C the conversation id `PB move new` printed (the last part of its address) followed by `-new` | `409`; `draft_exists` |
| 10 | `PB fresh call PUT /playbook-drafts/{D}/conversation '{"conversationId":"{K}-new"}' --pick "d['code']"` | `409`; `not_published` |
| 11 | `PB other call PUT /playbook-drafts/{D}/conversation '{}' --pick "d['code']"`; `PB other call PUT /playbook-drafts/00000000-0000-0000-0000-000000000000/conversation '{"conversationId":"x"}' --pick "d['code']"` | `400`, `invalid_body`; `404`, `draft_not_found` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step. Run it for `other` and `fresh` too.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py move clean
```
