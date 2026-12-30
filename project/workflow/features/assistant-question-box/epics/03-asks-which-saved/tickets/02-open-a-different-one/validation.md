# Validation 02 · "Open a different one" brings the question

Feature: `assistant-question-box` · Epic: `03-asks-which-saved` · Ticket: `02-open-a-different-one`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200 and the Start page shows the composer.

The Assistant's own sentences are never compared word by word. Only the product-drawn texts quoted below, counts and structure are checked. Wait for each turn to end (the composer is free again, or the box shows) before the next step.

## Preconditions

Created by the validator through the product. Call the playbook P: the first installed playbook listed on the Playbooks page; Q is one of the questions it answers.

- A: in a new conversation ask Q; if a box asks which one, pick "New from the playbook"; when the analysis opens, ask "Group it by service and call it QB-other by service"; choose "Save to Library".
- B: the same in another new conversation, asking "Show only the last 30 days and call it QB-other last month"; choose "Save to Library".
- Check on the Library page that both are listed; note the version number of each and the number of analyses listed.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open a new conversation and send "Open my analysis QB-other by service" | "QB-other by service" opens on the right with "Saved" in its header; at the end of the turn a line starts with "Opened", shows "QB-other by service" and ends with the link "Open a different one" |
| 2 | Choose "Open a different one" | On the person's side the tag "You chose Open a different one" shows, with no typed message for that turn; a box titled "Which one do you want to work on?" shows with the tag "Needs your answer" |
| 3 | Read the box and the right side | Rows include "QB-other by service" and "QB-other last month"; "New from the playbook" is set apart under a hairline; "QB-other by service" is still open on the right |
| 4 | Pick the row "QB-other last month" | The box is replaced by the person's bubble with the question as the box asked it (its words are the Assistant's) and "QB-other last month"; when the turn ends "QB-other last month" is open on the right with "Saved" in its header and the version noted for it |
| 5 | Reload the page | The tag "You chose Open a different one" and the bubble of step 4 are still in the conversation; no box is waiting |
| 6 | Open the Library | The same number of analyses as noted, and both test analyses on their noted versions |
| 7 | In the conversation, send "Summarize this in two lines" and, while the Assistant is working, choose the "Open a different one" link of the line from step 4's turn (or step 1's if step 4's turn shows none) | No new tag "You chose Open a different one" appears while that turn runs |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```
In the Library, select "QB-other by service" and "QB-other last month" and delete them. Delete the conversations opened by this validation from the list of conversations.
```
