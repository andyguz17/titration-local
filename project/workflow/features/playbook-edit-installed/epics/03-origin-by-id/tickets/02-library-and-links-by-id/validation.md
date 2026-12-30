# Validation 02 · The Library and the links go by id

Feature: `playbook-edit-installed` · Epic: `03-origin-by-id` · Ticket: `02-library-and-links-by-id`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3800/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `call` prints the status, then the value picked. <N> is the name of the playbook, printed by `new` after "playbook".
- `PB links new`; `PB links publish`; `PB links use "Links one" --save`; `PB links use "Links two" --save`.
- NEW is the name `Links renamed ` followed by the number at the end of <N>. `PB links rename "NEW"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5974/library | One group named NEW, with "2 analyses" in its heading, holding "Links one" and "Links two"; no group named <N> |
| 2 | Press the heading of NEW | Its two rows go; the rows of the other groups stay |
| 3 | Press it again and open "Links one" | The subtitle in the header says "from the playbook NEW 1.0.0"; <N> is nowhere on the page |
| 4 | Press NEW in that subtitle | Playbooks opens with NEW picked: its name is the title of the detail |
| 5 | In the Library choose "By date" | The row "Links one" names the playbook NEW |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step. The two saved analyses stay; their playbook's name carries this run's.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py links clean
```
