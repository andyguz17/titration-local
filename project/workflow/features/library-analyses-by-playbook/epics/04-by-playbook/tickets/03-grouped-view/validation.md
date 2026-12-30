# Validation 03 · By playbook and By date

Feature: `library-analyses-by-playbook` · Epic: `04-by-playbook` · Ticket: `03-grouped-view`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5762/library` prints `200`.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `LIB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0403`. Type it in full. It makes and reads test data; run `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py` without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- Run `LIB new` once, before step 1. It prints a name, called N below. Other validators work in the same Library, so every list is narrowed with the search, as the steps say.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5774/library and type N in the search | `By playbook` is pressed, `By date` is not. Three headings in this order: N `Alpha` with `Playbook · 2 analyses`; N `Beta` with `Playbook · 1 analysis`; `No playbook` with `Made by the Assistant · 2 analyses` |
| 2 | Read the rows under each heading | Alpha: `alpha two`, `alpha one`. Beta: `beta one`. No playbook: `free two`, `free one` |
| 3 | Press the control at the left of the heading Alpha | Its two rows are gone, its heading still says `Playbook · 2 analyses`, the other three rows are there |
| 4 | Pick the tab Reports, then Analyses | No `By date` control on Reports; on Analyses Alpha is still folded |
| 5 | Press the control of Alpha again | Its two rows are back |
| 6 | Press `By date` | No headings; `free two`, `alpha two`, `alpha one`, `beta one`, `free one`, in that order; the same six column names; the text of the table holds neither `Playbook ·` nor `No playbook` |
| 7 | Press `By playbook`, add ` alpha two` after N in the search | One heading, N `Alpha`, with `Playbook · 1 analysis`, and one row |
| 8 | `LIB save "just saved"`; reload the page and type N | `just saved` is the first row under Alpha, whose heading says `Playbook · 3 analyses`; the tab Analyses reads `6` |
| 9 | `LIB many 60` (allow five minutes); reload, type N, read the headings, then scroll to the end of the list | Beta is the first heading, with `Playbook · 61 analyses`; at the end `No playbook` shows with `free two` and `free one` |
| 10 | Go back to the top and fold Beta | Alpha and No playbook show with their rows, without a blank area |
| 11 | Pick Playbooks in the sidebar, then Library, and type N | `By playbook` is pressed and Beta is open |
| 12 | Read the browser console messages | No error-level message |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0403 clean
```
