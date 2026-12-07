# Validation 01 · The top bar as drawn

Feature: `shell-frame` · Epic: `03-top-bar-and-bell` · Ticket: `01-top-bar`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200.

## Preconditions

- The browser window is 1440 px wide. "The top bar" is the `header` at the top of the area right of the menu.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274/tasks and inspect the top bar | It contains no `input` or `textarea`, and no button or link whose accessible name contains "Ask" or "Search" |
| 2 | Read the top bar's text, leaving out its buttons and links | Empty: no title text |
| 3 | Compare positions | The theme toggle and the avatar are at the right end of the top bar, the avatar last |
| 4 | Open http://localhost:5274/data/sources, then http://localhost:5274/analyses, and repeat the checks of steps 1 and 2 | Same results on both pages |
| 5 | Press the theme toggle, then reload | After the press `html` has the class `dark`; after the reload it still has it. Press the toggle again: the class is gone |
| 6 | Click the avatar | Its menu opens. Press Escape: it closes |
| 7 | Press Ctrl+J | The Assistant panel opens at the right. Press Ctrl+J again: it closes |
| 8 | Press Ctrl+K | The palette opens. Press Escape: it closes |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing (leave the theme light)
```
