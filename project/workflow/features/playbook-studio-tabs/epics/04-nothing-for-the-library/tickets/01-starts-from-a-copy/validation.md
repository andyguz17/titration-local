# Validation 01 · The playbook starts from a copy

Feature: `playbook-studio-tabs` · Epic: `04-nothing-for-the-library` · Ticket: `01-starts-from-a-copy`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3900/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `PB copy new --library --no-draft`. It leaves a saved analysis and no playbook.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PB copy call GET /analyses/{A}/versions --pick "len(d.get('items', d) if isinstance(d, dict) else d)"`; keep the number as V | `200`; a number |
| 2 | `PB copy start`; `PB copy call GET /playbook-drafts/{D} --pick "len(d['pieces']), d['pieces'][0]['id'] != '{A}'"` | `200`; `(1, True)` |
| 3 | Open the studio's address | One tab; the panel shows `one` |
| 4 | `PB copy write 1 two`; reload | `written two`; the panel shows `two` |
| 5 | `PB copy call GET /analyses/{A}/versions --pick "len(d.get('items', d) if isinstance(d, dict) else d)"`; `PB copy call GET /analyses/{A} --pick "'two' in str(d)"` | `200` and V, the same number; `200` and `False` |
| 6 | Open `http://localhost:6074/library`, find the analysis whose name starts "Validation copy" and open it | There is one with that name; its page shows `one` |
| 7 | `PB copy call GET /playbook-drafts/{D}/publish-checks --pick "d['ready']"` | `200`; `True` |
| 8 | `PB copy call GET /playbook-drafts/{D} --pick "d['pieces'][0]['id']"` and keep it as C; `PB copy call DELETE /playbook-drafts/{D}`; `PB copy call GET /analyses/C`; `PB copy call GET /analyses/{A}` | `200` and an id; `200` or `204`; `404`; `200` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py copy clean
```
