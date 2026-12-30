# Validation 04 · The controls of an analysis and a report

Feature: `ui-standard-buttons` · Epic: `02-library-controls` · Ticket: `04-artifact-and-report-controls`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900, Storybook http://localhost:6906.

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- An analysis open on the right of a conversation. Create it: open http://localhost:6074, type `How many patients are there by gender?` in the composer and send it; wait up to 5 minutes until the answer ends and an analysis is shown on the right. If the analysis is shown as a row in the conversation, click the row so it opens on the right.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | With the analysis of the precondition open on the right, one `browser_evaluate` returning, for the buttons whose accessible names are `Export PDF`, `More` and `Close` in the header of the panel, each one's width, height, `borderTopWidth` and `borderTopLeftRadius` | For each button present: 32, 32, `1px`, `4px`. `Close` is present; a button the header does not show is skipped |
| 2 | One `browser_evaluate` returning, for the version control in the version line of the analysis (the button that names the version), its height, `borderTopWidth`, `borderTopLeftRadius` and `borderTopColor` | 28, `1px`, `4px`, and a colour (keep it for the next step) |
| 3 | Click the version control so its menu opens; one `browser_evaluate` returning its `borderTopColor` | A colour different from the one of step 2. Close the menu with Escape |
| 4 | Run the probe: one `browser_evaluate` call whose function is the whole content of `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/probe.js` | `corners` is empty; `shadows` is empty |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
