# Validation 02 · One line per analysis, a column per fact

Feature: `library-analyses-by-playbook` · Epic: `03-a-column-per-fact` · Ticket: `02-one-line-table`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5762/library` prints `200`.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `LIB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0302`. Type it in full. It makes and reads test data; run `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py` without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- Run `LIB new` once, before step 1. It prints a name, called N below. Other validators work in the same Library, so every list is narrowed with the search, as the steps say.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5774/library and type N in the search | The column names are `Analysis`, `Version`, `Reports`, `Data as of`, `Owner`, `Updated`, in that order |
| 2 | Read the row of `alpha two` | `Version 2`; a link `1 report`; a date `YYYY-MM-DD HH:mm` without `As of`, or `–`; `Maya Okafor`; `Today` and a time |
| 3 | Read the rows of `beta one` and `alpha one` | `beta one`: a link `2 reports`. `alpha one`: `None`, which is not a link |
| 4 | Read the whole text of the table | It holds neither `from the playbook` nor `made by the Assistant` nor `Status` |
| 5 | Pick `1 report` on the row of `alpha two` | The tab Reports is selected, the search field is empty and reports are listed |
| 6 | Pick the tab Analyses, type N, pick the name of `alpha two` | The analysis opens with that name; its version control says version 2; no question about which version |
| 7 | Read the browser console messages | No error-level message |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0302 clean
```
