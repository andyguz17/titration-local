# Validation 01 · In progress, Done, Reopen and notes

Feature: `tasks-page` · Epic: `04-status-and-notes` · Ticket: `01-status-band-notes`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

- `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; A=$($TS new "VAL0401 call the lab"); read O0 P0 D0 T0 M0 <<< "$($TS counts)"; echo $A $O0 $P0 $D0 $T0` (the numbers are the baseline: open, in progress, done, to do, with the task already counted).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks?task=<the id printed>` | The task "VAL0401 call the lab" with Open selected in its status control; the summary says "<to do> to do for you" with the baseline's to-do number |
| 2 | Choose In progress in the task's status control | The control shows In progress; Activity ends with "Maya Okafor started on it"; the row "VAL0401 call the lab" is not in the Open list; the filter's Open count is the baseline's open minus 1 and In progress is the baseline's plus 1; the summary's number is unchanged; the task is still shown on the right |
| 3 | Choose Done in the task's status control | A band says "Done by Maya Okafor" with a time and has a Reopen button, with no "Open that version"; Activity ends with "Maya Okafor marked it done"; the filter's Done count is the baseline's done plus 1; the summary's to-do number is the baseline's minus 1 |
| 4 | Reload the page | The band, the Done status and the three Activity lines ("created this by hand", "started on it", "marked it done") are still there |
| 5 | Click Reopen | The band is gone; the control shows Open; Activity ends with "Maya Okafor reopened this"; the summary's to-do number is the baseline's again |
| 6 | Choose the Open filter in the list | The row "VAL0401 call the lab" is listed |
| 7 | Click Add with the note field empty. In the shell: `$TS field $A "len(d['activity'])"` | `4` |
| 8 | Type `VAL0401 the lab answers Thursday` in "Add a note" and click Add | Activity ends with "Maya Okafor added a note: “VAL0401 the lab answers Thursday”"; the note field is empty |
| 9 | Reload the page | The note line is still the last Activity line |
| 10 | In the shell: `$TS field $A "(d['status'], d['done'], [a['kind'] for a in d['activity']])"` | `('open', None, ['created', 'started', 'done', 'reopened', 'note'])` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0401
```
