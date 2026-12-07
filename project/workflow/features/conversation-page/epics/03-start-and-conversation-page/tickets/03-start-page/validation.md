# Validation 03 · Start

Feature: `conversation-page` · Epic: `03-start-and-conversation-page` · Ticket: `03-start-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200.

## Preconditions

- The browser window is 1440 px wide and 900 px high, and the menu is expanded.
- This validation creates its own two conversations (steps 8 and 10). Other validators use the same stack at the same time: nothing here depends on which other conversations exist. Answers of the Assistant are never compared word by word.
- "The composer" is the text box named "Message to the Assistant" and the controls in the same box. "Disabled" means `aria-disabled="true"` or the `disabled` attribute. Times are shown in the browser's local zone.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/ and wait up to 30 s for the composer | The main region has a heading whose text is "Good morning, ", "Good afternoon, " or "Good evening, " followed by one name (for example "Good afternoon, Maya"); under it the text "What are we working on today?"; above the heading an image of the brand mark (the orb) |
| 2 | Inspect the composer | Its placeholder is "Ask about your lab, or say what you want to make"; it has a control "Attach" that is disabled, a control reading "No playbooks" that is disabled, and a button named "Send" that is disabled while the text box is empty |
| 3 | Read the text of the composer's box, leaving out the text box, "Attach", "No playbooks" and "Send" | Either empty, or one note that starts with "Data as of "; the words "Could not", "Retry" and "Loading" do not appear in it |
| 4 | Wait up to 30 s for a group named "Ways to start", then read its buttons in order | Exactly four buttons. In order, their names start with: "Analyse something"; "Write a report"; "Follow up on a finding"; "See our data" |
| 5 | Read the rest of the main region under the tiles | The heading "No playbooks yet"; a control "Browse playbooks" that is disabled; the text "Install one, or make your own, and the questions it answers show up here. Until then the Assistant answers from your data." |
| 6 | Note the address, click "Attach", then "No playbooks", then "Browse playbooks" | The address is still http://localhost:5474/ after each click and nothing opens |
| 7 | Type `/` in the composer and wait up to 10 s for a list named "Commands" (`role="listbox"`) | The list is shown and two of its options contain `/attention` and `/fresh`. Press Escape, then clear the text box |
| 8 | Type "Start check: how many patients do we have?" in the composer and press Enter. Wait up to 30 s for the address to change | The address is `http://localhost:5474/conversations/<id>` with a non-empty `<id>`; the main region shows the message "Start check: how many patients do we have?"; the greeting and the tiles are no longer shown |
| 9 | Wait up to 120 s for a text that starts with "Worked for" in the main region | The line appears under the question, and text of the Assistant's answer is shown under it |
| 10 | Open http://localhost:5474/, wait up to 30 s for the group "Ways to start" and click "See our data". Wait up to 30 s for the address to change | The address is `http://localhost:5474/conversations/<id>` with an `<id>` different from step 8's; the main region shows the message "What data do we receive and how fresh is it?" |
| 11 | Wait up to 120 s for a text that starts with "Worked for" in the main region | The line appears under the question, and text of the Assistant's answer is shown under it |
| 12 | Open http://localhost:5474/ and inspect the top bar (the `header` right of the menu) | It shows no title text (no element with `data-slot="topbar-title"`, or an empty one); the main region shows the greeting and no message of a conversation |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Conversations cannot be deleted from the product yet; the two created here stay on the slot's volume.

```sh
nothing
```
