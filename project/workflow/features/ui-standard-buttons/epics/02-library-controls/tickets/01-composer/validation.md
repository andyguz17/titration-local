# Validation 01 · The composer under the standard

Feature: `ui-standard-buttons` · Epic: `02-library-controls` · Ticket: `01-composer`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900, Storybook http://localhost:6906.

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6074. One `browser_evaluate` returning, for the element `[data-slot="composer-box"]`, its computed `borderTopLeftRadius` and `boxShadow` | `4px` and `none` |
| 2 | One `browser_evaluate` returning, for the button whose accessible name is `Send`, its width, height, `borderTopLeftRadius`, `boxShadow` and `backgroundColor` | 34, 34, `4px`, `none`, and an opaque colour that is neither white nor transparent |
| 3 | One `browser_evaluate` returning, for the button whose accessible name starts with `Attach`, its height, `borderTopWidth` and `borderTopLeftRadius` | 30, `1px`, `4px` |
| 4 | Type `How many patients are there by gender?` and send it. Within 5 seconds, one `browser_evaluate` returning, for the button whose accessible name is `Stop`, its `borderTopLeftRadius` (as a number) and `boxShadow` | A number of 4 or less, and `none`. If the turn ended before the read, send `And by age group?` and read again; the step fails only when Stop was on screen and did not match |
| 5 | Wait until the answer ends. Run the probe | `corners` is empty; `shadows` is empty |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
