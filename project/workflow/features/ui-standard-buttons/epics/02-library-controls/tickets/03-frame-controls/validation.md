# Validation 03 · The frame of the application

Feature: `ui-standard-buttons` · Epic: `02-library-controls` · Ticket: `03-frame-controls`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900, Storybook http://localhost:6906.

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6074 at a width of 1440 px with the menu open. Run the probe: one `browser_evaluate` call whose function is the whole content of `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/probe.js` | `corners` is empty; `shadows` is empty |
| 2 | Fold the menu to the rail with its control. Run the probe | `corners` is empty; `shadows` is empty. Open the menu again afterwards |
| 3 | One `browser_evaluate` returning, for the first element matching `[data-slot*="avatar"]` in the top bar, its width and its `borderTopLeftRadius` as a number | The element exists and the corner is at least half the width (a circle) |
| 4 | One `browser_evaluate` returning, for the theme toggle in the top bar (the button that switches light and dark), the largest corner of the button and of its parent | 4 or less for both |
| 5 | Click Playbooks in the menu. Run the probe | `corners` is empty; `shadows` is empty |
| 6 | Switch to the dark theme. Run the probe | `corners` is empty; `shadows` is empty. Switch back to the light theme afterwards |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
