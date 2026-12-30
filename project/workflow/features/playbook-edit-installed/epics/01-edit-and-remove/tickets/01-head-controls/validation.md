# Validation 01 · The pencil and the bin

Feature: `playbook-edit-installed` · Epic: `01-edit-and-remove` · Ticket: `01-head-controls`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3800/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `call` prints the status, then the value picked. <N> is the name of the playbook, printed by `new` after "playbook".
- `PB head new`, then `PB head publish`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5974/playbooks and pick <N> | The head shows <N> and under it a line that starts "v1.0.0"; at its right a button named "Edit this playbook", then one named "Remove", both with an icon and no text; nowhere "Open in the studio" nor "Made at" |
| 2 | Read the `title` of both buttons | "Edit this playbook" and "Remove" |
| 3 | Press "Edit this playbook" | The studio opens: a region named "Playbook" with <N> in its header and one tab |
| 4 | `PB head write 1 two`; open http://localhost:5974/playbooks and pick <N> | `written two`; the line under the name still starts "v1.0.0" and its row in the list says "Installed" |
| 5 | `PB head call GET /playbooks --pick "sum(i['name']=='<N>' for i in d['items'])"`, with the name in place of <N> | `200`; `1` |
| 6 | Press "Remove" | No question is asked; the bin goes; "Edit this playbook" stays; Install is offered |
| 7 | Press "Edit this playbook" | The studio opens on <N> |
| 8 | On Playbooks, pick a playbook that Helios made whose row says "Installed"; if none does, press Install in the row of one, then pick it | A button "Remove" with an icon and no text; no "Edit this playbook" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step. If step 8 installed a Helios playbook, press its "Remove".

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py head clean
```
