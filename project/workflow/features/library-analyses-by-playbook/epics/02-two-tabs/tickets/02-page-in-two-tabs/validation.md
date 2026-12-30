# Validation 02 · The Library in two tabs

Feature: `library-analyses-by-playbook` · Epic: `02-two-tabs` · Ticket: `02-page-in-two-tabs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5762/library` prints `200`.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `LIB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0202`. Type it in full. It makes and reads test data; run `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py` without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- Run `LIB new` once, before step 1. It prints a name, called N below. Other validators work in the same Library, so every list is narrowed with the search, as the steps say.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5774/library | Title `Library`; the sentence `Everything you and your team saved. Reports are in their own tab.`; a link or button `New conversation`; exactly two tabs, the first named Analyses and selected, the second Reports, each followed by a number; the word `All` is not a tab nor a filter |
| 2 | Type N in the search field and wait for the list | The tabs read Analyses `5` and Reports `3` |
| 3 | Read the names listed | Five analyses: N followed by `free two`, `alpha two`, `alpha one`, `beta one`, `free one`. Neither `draft` nor any `report` |
| 4 | Pick the tab Reports | The search still holds N; three rows: N followed by `report one`, `report two`, `report three`; columns `Name`, `Data`, `Owner`, `Updated` |
| 5 | Pick the row of `report three` | The report opens; the address holds `/library/reports/` |
| 6 | Close it | The Library, with the tabs |
| 7 | Read the browser console messages | No error-level message |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0202 clean
```
