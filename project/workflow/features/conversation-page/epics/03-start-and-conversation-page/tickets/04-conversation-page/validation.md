# Validation 04 · The conversation page

Feature: `conversation-page` · Epic: `03-start-and-conversation-page` · Ticket: `04-conversation-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200.

## Preconditions

- The browser window is 1440 px wide and 900 px high, and the menu is expanded.
- This validation creates its own three conversations (steps 1, 9 and 12). Other validators use the same stack at the same time: nothing here depends on which other conversations exist. Answers of the Assistant are never compared word by word; only the structure named in "Expect" is checked.
- "The composer" is the text box named "Message to the Assistant" and the controls in the same box. "The question" is the person's message shown in the thread. "Disabled" means `aria-disabled="true"` or the `disabled` attribute.
- "The work line" is the button inside an element with `data-slot="trace"`; "the trace" is the element with `data-slot="trace-content"` that shows under it when it is open. "The live line" is the element with `data-slot="trace-live"`. A "status line" is an element with `data-slot="turn-status"`.
- APPROVE is the approving button of the card: named "Approve plan" on a Plan of several steps, "Accept" on a single proposal. Either is right.
- Steps 9 and 12 depend on timing. If the answer ended before the action could be done, repeat the step from its start (open http://localhost:5474/ and ask again), up to three times; only a third miss is a failure.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/, type "Page check: how many patients do we have?" in the composer and press Enter. Wait up to 30 s for the address to change | The address is `http://localhost:5474/conversations/<id>`. Note it as ADDRESS-A. The question "Page check: how many patients do we have?" is shown in the main region |
| 2 | Wait up to 120 s for a text that starts with "Worked for" in the main region | A work line whose text starts with "Worked for " followed by a number and "s"; under it text of the Assistant's answer; under the answer a line that ends with "How this was counted"; there is no status line |
| 3 | Inspect the composer | Its placeholder is "Ask a follow-up"; it has a button named "Send" and no button named "Stop"; "Attach" is disabled; the composer's box has no chip (no element with `data-slot="context-chip"`) and no text that starts with "On " |
| 4 | In one evaluation read: `getBoundingClientRect()` of the composer's text box and of `[data-slot="page-container"]`, the `bottom` of `[data-slot="split-conversation-foot"]`, `window.innerHeight`, and `document.scrollingElement.scrollHeight` and `clientHeight` | The horizontal centre of the text box is within 60 px of the horizontal centre of the page container; the foot's bottom is not below `window.innerHeight`; `scrollHeight` equals `clientHeight` (the window does not scroll); the question is inside `[data-slot="split-conversation-body"]` |
| 5 | Click the work line ("Worked for …") | Its `aria-expanded` becomes `true` and the trace shows under it. Click it again: `aria-expanded` becomes `false` and the trace is gone |
| 6 | Click "How this was counted" | The work line's `aria-expanded` is `true` and the trace shows under it |
| 7 | Type `/` in the composer and wait up to 10 s for a list named "Commands" (`role="listbox"`) | The list is shown and two of its options contain `/attention` and `/fresh`. Press Escape, then clear the text box |
| 8 | In one evaluation run `(() => { const f = window.fetch; window.fetch = (input, init) => { const url = typeof input === "string" ? input : input.url; return url.includes("/api/assistant") ? Promise.reject(new TypeError("Failed to fetch")) : f(input, init); }; })()` (it makes the Assistant unreachable for this tab only). Then type "Page check: and how many are women?" in the composer, press Enter and wait up to 30 s for the text "Not sent" | The question "Page check: and how many are women?" stays in the thread; a status line reads "Not sent · the Assistant is not connected · Retry" with "Retry" as a button; the page shows "The Assistant is not connected yet. Your question is kept in this conversation." Then reload the page (the tab reaches the Assistant again) and wait up to 30 s: the question "Page check: how many patients do we have?" is shown again |
| 9 | Open http://localhost:5474/, type "Page check: create an analysis of patients by gender and by age group, with a chart for each" in the composer and press Enter. Wait up to 30 s for a button named "Stop" in the composer | While the button "Stop" is there: the composer has no button "Send", its placeholder is "Add something while it works", and the main region shows the question and a live line with some text |
| 10 | Click "Stop" and wait up to 30 s for the button "Send" | The composer shows "Send" and no "Stop"; its placeholder is "Ask a follow-up"; the turn shows a status line that reads "Stopped" (a Plan that stopped reads "Stopped after step …" in its card instead) |
| 11 | Type "Page check: how many patients do we have?" in the composer and press Enter. Wait up to 120 s for a text that starts with "Worked for" | The new question shows at the end of the thread, and a work line starting with "Worked for" with an answer under it follows it |
| 12 | Open http://localhost:5474/, type "Page check: create an analysis of patients by gender" in the composer and press Enter. Wait up to 120 s for a button APPROVE, or for buttons that answer a question of the Assistant | The address is `http://localhost:5474/conversations/<id>`. Either a card with APPROVE is shown, or the Assistant asked a question with option buttons |
| 13 | Only if step 12 ended on a question: click its first option and wait up to 120 s for a button APPROVE (if another question comes, answer it the same way, at most three times) | The option pressed shows as the answer in place of the buttons, and a card with APPROVE is shown |
| 14 | Inspect the card | It lists at least one step, and has the buttons "Reject" and APPROVE; APPROVE is disabled; the card shows the text "Analyses and reports cannot be made from a conversation yet."; the composer's placeholder is "Waiting for your answer" |
| 15 | Click APPROVE (force the click if the browser refuses it) and wait 5 s | The address is still `http://localhost:5474/conversations/<id>` of step 12; the card still has the button APPROVE, disabled; no text that starts with "Plan approved" is shown |
| 15b | Open ADDRESS-A. In one evaluation read `getComputedStyle` `backgroundColor`, `borderTopWidth` and `boxShadow` of `[data-slot="split-conversation"]`, the `getBoundingClientRect()` of the question's element and of `[data-slot="split-conversation"]`, and whether `[data-slot="dot-grid"]` exists | The background colour is `rgba(0, 0, 0, 0)` (no card), the border width is `0px` and the shadow is `none` or has only zero offsets, blur and spread; the question's left edge is at least 16 px right of the conversation's left edge and its right edge at least 16 px left of the conversation's right edge; a `dot-grid` element exists |
| 16 | Open http://localhost:5474/conversations/00000000-0000-4000-8000-000000000000 and wait up to 30 s for the text "does not exist" | The main region shows "This conversation does not exist."; there is no text box named "Message to the Assistant" and no question in the main region; the menu and the top bar are shown |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Conversations cannot be deleted from the product yet; the three created here stay on the slot's volume. No analysis is created: the Plan is held.

```sh
nothing
```
