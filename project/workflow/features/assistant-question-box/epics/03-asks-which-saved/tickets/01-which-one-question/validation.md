# Validation 01 · The question "Which one do you want to work on?"

Feature: `assistant-question-box` · Epic: `03-asks-which-saved` · Ticket: `01-which-one-question`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: GET http://localhost:6074 answers 200 and the Start page shows the composer.

The Assistant's own sentences are never compared word by word. Only the product-drawn texts quoted below, counts and structure are checked. Wait for each turn to end (the composer is free again, or the box shows) before the next step.

## Preconditions

Created by the validator through the product, in this order. Call the playbook P: the first installed playbook listed on the Playbooks page; note its name and version, and one of the questions it answers (Q).

- A: in a new conversation ask Q; when the analysis opens, ask "Group it by service and call it QB-which by service"; choose "Save to Library".
- B: in a new conversation ask Q; when the analysis opens choose "New from the playbook" if a box asks which one; then ask "Show only the last 30 days and call it QB-which last month"; choose "Save to Library".
- Check on the Library page that "QB-which by service" and "QB-which last month" are listed; note the version number of each. If either is missing, report `preconditions: could not save <name>`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open a new conversation and send Q exactly as the playbook lists it | A box shows with the title "Which one do you want to work on?", the tag "Needs your answer" and, at the right of its head, "N saved" where N is the number of rows above the hairline (at least 2) |
| 2 | Read the rows | One row is named "QB-which by service" and one "QB-which last month"; under the hairline one row reads "New from the playbook" with P's name and version on its second line; the box has no button row at its foot and no "Something else…" field |
| 3 | Read the second line of the row "QB-which by service" | Four parts separated by " · "; the first is "Yours"; the second is "version " followed by the version noted for it in the Library; the third is a date; the fourth is not empty |
| 4 | Look at the composer and the right side | Placeholder "Or say which one in your own words"; under the composer "The Assistant is waiting for your answer above" with no "of"; no panel is open on the right; the text "The Assistant asks only when it cannot tell which analysis you mean." is nowhere on the page |
| 5 | Open the Library in another tab | Its list of analyses is the same as before step 1 (no new analysis) |
| 6 | Back in the conversation, pick the row "QB-which by service" | The box is gone; a bubble on the person's side shows "Which one do you want to work on?" in small type and "QB-which by service" under it; when the turn ends the panel on the right shows "QB-which by service" with "Saved" in its header and the version noted for it |
| 7 | Reload the page | The bubble of step 6 is still there, no box is waiting, the same analysis is open on the right |
| 8 | Library, row "QB-which by service" | Same version number as noted (no version was made) |
| 9 | New conversation, send Q, and when the box shows pick "New from the playbook" | An analysis opens on the right without "Saved" in its header; the Library still lists "QB-which by service" and "QB-which last month" with their noted versions and no further saved analysis |
| 10 | New conversation, send Q, and when the box shows type "the one for last month" in the composer and send | The box is gone and, when the turn ends, "QB-which last month" is open on the right with "Saved" in its header |
| 11 | New conversation, send "Open my analysis QB-which by service" | No box titled "Which one do you want to work on?" shows; "QB-which by service" opens on the right |
| 12 | In every box seen in steps 1, 9 and 10 | No row offered a choice of version: each saved row showed exactly one "version N" and no control to change it |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```
In the Library, select "QB-which by service" and "QB-which last month" and delete them. Delete the conversations opened by this validation from the list of conversations.
```
