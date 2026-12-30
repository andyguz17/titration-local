# Validation 01 · Flat floating pieces

Feature: `ui-standard-buttons` · Epic: `03-floating-pieces` · Ticket: `01-flat-floating-pieces`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900, Storybook http://localhost:6906.

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- An analysis open on the right of a conversation. Create it: open http://localhost:6074, type `How many patients are there by gender?` in the composer and send it; wait up to 5 minutes until the answer ends and an analysis is shown on the right. If the analysis is shown as a row in the conversation, click the row so it opens on the right.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6074. Click the avatar in the top bar so its menu opens. One `browser_evaluate` returning, for the visible element with `role="menu"`, its `borderTopWidth`, its largest corner as a number and its `boxShadow`; if the border is `0px`, read the three from its closest ancestor that has a border | `1px`, 4 or less, `none`. Close the menu with Escape |
| 2 | Type `/` in the composer. One `browser_evaluate` returning the same three values for the menu that opened (the element with `role="listbox"` or `role="menu"`, or its closest ancestor with a border) | `1px`, 4 or less, `none`. Clear the composer |
| 3 | Open the conversation of the precondition with its analysis on the right and click the version control. One `browser_evaluate` returning the same three values for the menu that opened | `1px`, 4 or less, `none`. Close it with Escape |
| 4 | Hover `Close` in the header of the analysis until its tooltip shows. One `browser_evaluate` returning, for the visible element with `role="tooltip"` (or its closest ancestor with a border), `borderTopWidth`, the largest corner and `boxShadow` | `1px`, 4 or less, `none`. If no tooltip shows within 3 seconds, hover `More` instead; the step fails when no icon button of the header shows a tooltip |
| 5 | With the version menu open again, run the probe | `shadows` is empty |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
