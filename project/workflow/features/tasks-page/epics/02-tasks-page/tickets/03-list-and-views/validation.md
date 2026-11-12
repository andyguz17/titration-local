# Validation 03 · The list: views, summary, search, filter, rows and the empty state

Feature: `tasks-page` · Epic: `02-tasks-page` · Ticket: `03-list-and-views`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

- `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"`.
- Nothing is to do: `$TS counts` prints a line beginning `0 0`. If it does not, the run cannot start: report `precondition: to-do tasks exist`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks` | Head "Tasks" with the lede beginning "What you have to do."; buttons Ask and New task; Mine selected; the summary "Nothing to do for you"; the filter shows Open 0 and In progress 0; the text "Nothing for you right now"; on the right "Tasks you create show up here." and a New task button; Ask to add is disabled |
| 2 | Try to click Team, then hover it | Mine stays selected; the hint "Team arrives when more people can sign in" shows |
| 3 | In the shell: `A=$($TS new "VAL0203 call the lab" $($TS tomorrow)); B=$($TS new "VAL0203 book the room" "" '{"kind":"page","label":"Reports","href":"/reports","id":null,"version":null}')`. Reload the page | The summary says "2 to do for you" and "1 due tomorrow"; Mine 2; Open 2; two rows; the first row is "VAL0203 call the lab", its label says "General" and its date contains "tomorrow"; the second is "VAL0203 book the room", its label contains "Reports", and it has no date; both say "Created by hand" |
| 4 | Type `lab` in the search "Search tasks" | Only the row "VAL0203 call the lab" remains, with "lab" marked; the search says "1 of 2 match" |
| 5 | Click the × of the search | Both rows are back; no "match" text |
| 6 | Choose In progress | No rows; "Nothing for you right now"; the address contains `status=in-progress` |
| 7 | Reload | In progress is still selected |
| 8 | In the shell: `$TS status $A in-progress`. Reload, then choose Open | In progress showed the row "VAL0203 call the lab" and the count 1; after choosing Open: Open 1, one row "VAL0203 book the room", the address has no `status` |
| 9 | Click the row "VAL0203 book the room" | The row is marked selected and the address contains `task=` |
| 10 | Click New task in the head | The address is `/tasks/new` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0203
```
