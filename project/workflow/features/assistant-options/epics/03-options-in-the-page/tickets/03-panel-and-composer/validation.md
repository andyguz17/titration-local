# Validation 03 · Panel, composer and the answer

Feature: `assistant-options` · Epic: `03-options-in-the-page` · Ticket: `03-panel-and-composer`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200.

## Preconditions

- An analysis made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table" and wait until the panel on the right shows the page and the version line reads "Version 1" (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In that conversation send "Show me other ways to compare the genders" and wait up to 3 minutes | the panel on the right shows, inside the page, a block with a dashed border labelled "The Assistant is waiting for your choice · not in the analysis yet"; no option is ticked; a disabled button reads "Add the chosen"; the composer's placeholder is "Or say which one you want in your own words" and the line under the composer is "An open question gets options to choose from. A precise one is done as asked." |
| 2 | Press the name of the first option, then the drawing of the second | both show a ticked box; the primary button reads "Add the 2 chosen" and is enabled |
| 3 | Press the first option again | the button reads "Add the 1 chosen" |
| 4 | Choose Source in the header, then Visual | Source shows code and none of the option names; Visual shows the block again |
| 5 | Close the panel with its Close button, then reload the page | the panel is open again with the block; nothing is ticked |
| 6 | Press Cancel and wait up to 1 minute | the block is gone; the version line reads "Version 1"; the thread shows "Answered: Cancel"; the placeholder is "Ask, or say what to change on the right" |
| 7 | Send "Show me other ways to compare the genders" again, wait up to 3 minutes, tick the first option and press "Add the 1 chosen"; wait up to 3 minutes | the block is gone; the version line reads "Version 2"; the thread shows "Answered: " followed by the name of that option |
| 8 | Look for the field "None of these?" in step 1's block (repeat step 1's question if needed and press Cancel afterwards) | the field and the button "More options" are disabled |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation from the list of conversations.
```
