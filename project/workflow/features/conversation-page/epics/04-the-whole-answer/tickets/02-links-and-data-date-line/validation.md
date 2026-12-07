# Validation 02 · Links inside the product and the data date line

Feature: `conversation-page` · Epic: `04-the-whole-answer` · Ticket: `02-links-and-data-date-line`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200.

## Preconditions

- The browser window is 1440 px wide and has one tab. Other validations use the same stack at the same time: this one works only in the two conversations it creates (steps 1 and 7) and never opens a row of Recent.
- "The composer" is the text field named "Message to the Assistant". "Send" a message means type it in the composer and press Enter.
- "The answer has ended" means the composer shows the Send button and no Stop button. Wording of answers is never checked.
- "An in-product link" is a link inside the text of an answer (not in the menu, the top bar or the line under the answer) whose `href` starts with `/`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/, send "How many patients do we have?" | The address becomes `http://localhost:5474/conversations/<id>`. Note it as conversation A |
| 2 | Wait until the Stop button is gone from the composer (up to 120 s) | A line starting "Worked for" and an answer show; no question with options was shown and nothing else opened: the address is still conversation A and the page has no panel beside the thread |
| 3 | Read the line under the answer (join its parts with single spaces) | It reads either "From your data · De-identified sample · How this was counted", or it starts with "From your data · as of " followed by a date and ends with "· How this was counted" |
| 4 | Read every line under an ended answer in this conversation, and the text of the answer | No line starts with "data as of" or "Data as of"; every line that shows ends with "How this was counted"; no sentence of the answer text starts with "Sources" |
| 5 | Under the answer found in step 3, press "How this was counted" | The trace of steps of that turn opens under its "Worked for" line: at least one step line shows, and the "Worked for" control reads as expanded (`aria-expanded="true"`) |
| 6 | Press the "Worked for" line of the same turn | The same trace closes (`aria-expanded="false"`); pressing "How this was counted" again opens it again |
| 7 | Open http://localhost:5474/, send "Which collectors have the most contaminated blood cultures?" | The address becomes `http://localhost:5474/conversations/<id>`, different from conversation A. Note it as conversation B |
| 8 | Wait until the Stop button is gone from the composer (up to 120 s) | An answer in text shows under a "Worked for" line. No question with options is shown: no button reading "Stop here" and no group of option buttons waiting for an answer; the composer's placeholder is not "Waiting for your answer" |
| 9 | Look for an in-product link in the answers of conversation B. If there is none, send "Where in Titration can I see the data we receive? Link the page.", wait until the Stop button is gone (up to 120 s) and look again; repeat once more with "Link me to the Tasks page." if needed (three questions at most) | At least one in-product link exists. None after three questions is a failure. Note its `href` as the target. It has no `target="_blank"` |
| 10 | Run in the page `window.__sameDocument = true`, then click the link noted in step 9 | The address is `http://localhost:5474` followed by the target; the browser still has one tab; the menu with "New conversation" and the top bar are shown; evaluating `window.__sameDocument` gives `true` (the product was not loaded again) |
| 11 | Go back in the browser | The address is conversation B and the thread shows its questions and answers; `window.__sameDocument` is still `true` |
| 12 | Send "Write this exact Markdown link in your answer: [Example site](https://example.com/)", wait until the Stop button is gone (up to 120 s), and find a link in the new answer whose `href` starts with `https://example.com` | That link has `target="_blank"`. If the Assistant wrote no such link, send the same message once more; if there is still none, this step counts as matched without the check |
| 13 | Reload the page and wait for the thread (up to 30 s) | The address is conversation B; the in-product link of step 9 is still a link with the same `href` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (conversations cannot be deleted from the product yet; the two created here stay on the slot's volume)
```
