# Validation 03 · Recent in the menu

Feature: `shell-frame` · Epic: `02-menu` · Ticket: `03-recent`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:3100/health answers 200.

## Preconditions

- The browser window is 1440 px wide and the menu is expanded. "Disabled" means `aria-disabled="true"` or the `disabled` attribute.
- Six conversations named by this validation exist. Create them one after another, in this order, from http://localhost:5274/tasks: press Ctrl+J to open the Assistant panel, start a new conversation in the panel, send the question, and wait until the Assistant has answered before the next one. Questions: "Recent check 1", "Recent check 2", "Recent check 3", "Recent check 4", "Recent check 5", and last "Recent check 6 with a very long name that cannot fit in the menu".

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Without reloading after the sixth question, read the Recent section of the menu | The label "Recent" with "See all" beside it, and exactly five rows |
| 2 | Read the first row | Its text starts with "Recent check 6 with a very long name"; its height equals one line of text |
| 3 | Read rows two to five | In order they start with "Recent check 5", "Recent check 4", "Recent check 3", "Recent check 2"; no row shows "Recent check 1" |
| 4 | Inspect the five rows and "See all" | All six are disabled; none carries `aria-current="page"` |
| 5 | Close the Assistant panel (Ctrl+J), note the address, click the first row, then "See all" | The address does not change and the Assistant panel stays closed after each click |
| 6 | Reload the page | Recent shows the same five rows in the same order |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing (conversations cannot be deleted yet; they stay on the slot's volume)
```
