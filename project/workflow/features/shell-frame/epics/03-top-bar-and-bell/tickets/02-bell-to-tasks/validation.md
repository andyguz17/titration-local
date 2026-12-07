# Validation 02 · The bell counts open tasks and opens Tasks

Feature: `shell-frame` · Epic: `03-top-bar-and-bell` · Ticket: `02-bell-to-tasks`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200.

## Preconditions

- The browser window is 1440 px wide. "The bell" is the link in the top bar (`header`) whose accessible name is "Tasks" or ends with "opens Tasks".
- No open task exists. Check on http://localhost:5274/tasks; if any task is open or in progress, open it and mark it done from the page until none is left.
- No other validation of this feature creates tasks.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274/data/sources and read the bell | Its accessible name is "Tasks" and its text content has no digit; it is left of the theme toggle |
| 2 | Open http://localhost:5274/tasks/new, fill every required field with "Bell check 1" (pick any offered value where the field is a choice) and save | The task is created and the bell, without a reload, shows "1" |
| 3 | Create a second task the same way with "Bell check 2" | The bell shows "2"; its accessible name is "2 to do, opens Tasks" |
| 4 | Open http://localhost:5274/data/sources (a full page load) | The bell shows "2" |
| 5 | Click the bell | The address is http://localhost:5274/tasks; the Tasks entry of the menu is current (`aria-current="page"` or `data-active="true"`) and shows no digit |
| 6 | Open "Bell check 1" and mark it done from the page | The bell shows "1" without a reload |
| 7 | Press the theme toggle | `html` has the class `dark`; the bell still shows "1". Press the toggle again |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Mark "Bell check 2" done from the Tasks page (and "Bell check 1" if step 6 did not run), so no open task is left.

```sh
nothing else
```
