# Validation 01 · The origin keeps the playbook's id

Feature: `playbook-edit-installed` · Epic: `03-origin-by-id` · Ticket: `01-origin-keeps-the-playbook-id`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3800/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `call` prints the status, then the value picked. <N> is the name of the playbook, printed by `new` after "playbook".
- `PB origin new`; `PB origin publish`; `PB origin use "Origin one" --save`; `PB origin use "Origin two" --save`; `PB origin use "Origin three"`.
- NEW is the name `Renamed ` followed by the number at the end of <N>.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PB origin call GET /analyses/{U1} --pick "d['origin']['kind'], d['origin']['playbookId']=='{P}', d['origin']['name']=='{N}', d['origin']['version']"` | `200`; `('playbook', True, True, '1.0.0')` |
| 2 | `PB origin call POST /reports/pages '{"conversationId":"{K}-use-1","analysisId":"{U1}"}' --pick "d['id'], d['origin']['playbookId']=='{P}'"` | `201`; an id, kept as R, and `True` |
| 3 | `PB origin rename "NEW"` | `published 1.1.0 NEW` |
| 4 | `PB origin call GET /analyses/{U1} --pick "d['origin']['name'], d['origin']['playbookId']=='{P}', d['origin']['version']"`; the same with {U3} | `200`; `('NEW', True, '1.0.0')`; twice |
| 5 | `PB origin call GET /reports/pages/R --pick "d['origin']['name']"` | `200`; `NEW` |
| 6 | `PB origin call GET "/library?kind=analysis&order=playbook&limit=50" --pick "[(g['playbook'],g['count']) for g in d['groups'] if g['playbookId']=='{P}']"` | `200`; `[('NEW', 2)]` |
| 7 | `PB origin call GET "/library?kind=analysis&q=Renamed" --pick "sorted(i['title'] for i in d['items'] if i['origin']['playbookId']=='{P}')"` | `200`; `['Origin one', 'Origin two']` |
| 8 | `PB origin call GET "/library?kind=analysis&q=Validation%20origin" --pick "[i['title'] for i in d['items'] if i['origin']['playbookId']=='{P}']"` | `200`; `[]` |
| 9 | `PB origin call PUT /analyses/{U2}/title '{"title":"origin ONE","setBy":"person"}' --pick "'refused'"` | `409`; `refused` |
| 10 | `PB origin call GET /analyses/{U1}/versions --pick "'Made from the playbook NEW' in json.dumps(d), '{N}' in json.dumps(d)"` | `200`; the first value is `True` |
| 11 | `PB origin call DELETE /playbooks/{P}/install --pick "'removed'"`; `PB origin call GET /analyses/{U1} --pick "d['origin']['name']"` | `204`, `removed`; `200`, `NEW` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step. The two saved analyses and the report stay; their names carry this run's.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py origin clean
```
