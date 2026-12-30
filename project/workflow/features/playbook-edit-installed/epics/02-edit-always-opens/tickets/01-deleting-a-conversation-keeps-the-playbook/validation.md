# Validation 01 · Deleting a conversation keeps a published playbook whole

Feature: `playbook-edit-installed` · Epic: `02-edit-always-opens` · Ticket: `01-deleting-a-conversation-keeps-the-playbook`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3800/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `call` prints the status, then the value picked. <N> is the name of the playbook, printed by `new` after "playbook".
- `PB whole new`; `PB whole add "Second analysis"`; `PB whole publish`; `PB whole write 1 two`.
- `PB gone new`: a second playbook, never published.
- `PB whole call POST /analyses/pages '{"title":"Loose","conversationId":"{K}-loose","origin":{"kind":"assistant"}}' --pick "d['id']"`: prints `201` and an id, kept as LOOSE.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PB whole show` | `'status': 'published'`, `'unpublishedChanges': True`, then two analyses |
| 2 | `PB whole call GET /playbook-drafts/{D} --pick "[p['id'] for p in d['pieces']]"` | `200` and two ids; keep them as P1 and P2 |
| 3 | `PB whole forget`; `PB gone forget` | `conversation 404` twice |
| 4 | `PB whole show` | The same three lines as step 1 |
| 5 | `PB whole call GET /analyses/P1 --pick "d['id']"`, and the same with P2 | `200` and the id, twice |
| 6 | `PB whole call GET /playbook-drafts/{D}/changes --pick "d['items'][0]['sentence']"` | `200`; `Page two` |
| 7 | `PB gone call GET /playbook-drafts/{D} --pick "d['code']"`; `PB gone call GET /analyses/{A} --pick "'gone'"` | `404`, `draft_not_found`; `404`, `gone` |
| 8 | `PB whole publish` | `published 1.1.0` |
| 9 | `PB whole call POST /analyses/pages/delete-by-conversation '{"conversationIds":["{K}-loose"]}' --pick "'done'"`; `PB whole call GET /analyses/LOOSE --pick "'gone'"` | `204`, `done`; `404`, `gone` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step. Run it for `gone` too; a 404 there is fine.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py whole clean
```
