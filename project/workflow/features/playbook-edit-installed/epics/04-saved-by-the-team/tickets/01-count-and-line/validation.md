# Validation 01 · The count and the line

Feature: `playbook-edit-installed` · Epic: `04-saved-by-the-team` · Ticket: `01-count-and-line`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3800/health` prints `200`.

## Preconditions

- `PB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py`. Type it in full. It makes and reads test data; run it without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- `call` prints the status, then the value picked. <N> is the name of the playbook, printed by `new` after "playbook".
- `PB count new`; `PB count publish`.
- NEW is the name `Count renamed ` followed by the number at the end of <N>.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PB count call GET /playbooks/{P} --pick "d['savedAnalyses']"`; open http://localhost:5974/playbooks and pick <N> | `200`, `0`; the section "Analyses" has one analysis and nowhere "Your team saved" |
| 2 | `PB count use "Count one" --save`; `PB count use "Count loose"`; reload and pick <N> | `saved Count one`; `not saved Count loose`; under the analysis, inside the same section: "Your team saved 1 analysis that started from this playbook. See it in the Library" |
| 3 | `PB count use "Count two" --save`; open the Library, then Playbooks, without reloading, and pick <N> | "Your team saved 2 analyses that started from this playbook. See them in the Library" |
| 4 | Look for "Count one" and "Count two" on the page | Neither is there |
| 5 | Press "See them in the Library" | The Library opens, by playbook; the group <N> says "2 analyses" |
| 6 | `PB count rename "NEW"`; open http://localhost:5974/playbooks and pick NEW | `published 1.1.0 NEW`; the line still says 2 |
| 7 | Press "Remove" | The line still says 2 |
| 8 | Pick a playbook that Helios made | Nowhere "Your team saved" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step. The two saved analyses stay.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py count clean
```
