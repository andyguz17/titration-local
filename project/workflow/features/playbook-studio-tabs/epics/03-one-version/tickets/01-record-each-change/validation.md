# Validation 01 · Each change of a draft is kept

Feature: `playbook-studio-tabs` · Epic: `03-one-version` · Ticket: `01-record-each-change`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3900/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `PB log new`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PB log call GET /playbook-drafts/{D}/changes --pick "[i['sentence'] for i in d['items']][-1].startswith('Started from')"` | `200`; `True` |
| 2 | `PB log write 1 two --turn log-a`; `PB log write 1 three --turn log-a`; `PB log write 1 four --turn log-b`; `PB log call GET /playbook-drafts/{D}/changes --pick "[i['sentence'] for i in d['items']][:2], all(i['madeAt'] for i in d['items'])"` | `200`; `(['Page four', 'Page three'], True)` |
| 3 | `PB log add "Second analysis"`; `PB log call GET /playbook-drafts/{D}/changes --pick "d['items'][0]['sentence']"` | `200`; `Added Second analysis` |
| 4 | `PB log call GET /playbook-drafts/{D}/changes --pick "d['items'][1]['id']"` and keep the id as C; `PB log call GET /playbook-drafts/{D}/changes/C --pick "d['sentence'], len(d['pieces'])"` | `200` and an id; `200`; `('Page four', 1)` |
| 5 | `PB log call GET /playbook-drafts/{D}/changes/00000000-0000-0000-0000-000000000000 --pick "d['code']"` | `404`; `change_not_found` |
| 6 | `PB log call DELETE /playbook-drafts/{D}/pieces/{2}`; `PB log call GET /playbook-drafts/{D}/changes --pick "d['items'][0]['sentence']"` | `200`; `200`; `Removed Second analysis` |
| 7 | `PB log publish`; `PB log call GET /playbook-drafts/{D}/changes --pick "d['items']"` | `published 1.0.0`; `200`; `[]` |
| 8 | `PB log write 1 five`; `PB log call GET /playbook-drafts/{D}/changes --pick "[i['sentence'] for i in d['items']]"`; `PB log show` | `200`; `['Page five']`; the first line holds `'nextVersion': '1.1.0'` and `'unpublishedChanges': True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py log clean
```
