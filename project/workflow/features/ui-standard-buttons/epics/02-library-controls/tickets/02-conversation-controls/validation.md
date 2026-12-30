# Validation 02 · The controls of a conversation

Feature: `ui-standard-buttons` · Epic: `02-library-controls` · Ticket: `02-conversation-controls`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900, Storybook http://localhost:6906.

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- An answer of the Assistant: open the web, send `How many patients are there by gender?` and wait up to 5 minutes until the answer ends.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6074. Run the probe: one `browser_evaluate` call whose function is the whole content of `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/probe.js` | `corners` is empty; `shadows` is empty |
| 2 | Type `/` in the composer. Run the probe | `corners` is empty |
| 3 | Clear the composer. Open the conversation of the precondition. Run the probe | `corners` is empty; `shadows` is empty |
| 4 | Click Library in the menu. Run the probe | `corners` is empty; `shadows` is empty |
| 5 | In the conversation of the precondition, press Tab until a text-only action of the answer (for example the line that shows the steps) holds the focus; one `browser_evaluate` returning `getComputedStyle(document.activeElement).outlineStyle` and `outlineWidth` | `outlineStyle` is not `none` and `outlineWidth` is not `0px`. If the answer has no text-only action, the step passes |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
