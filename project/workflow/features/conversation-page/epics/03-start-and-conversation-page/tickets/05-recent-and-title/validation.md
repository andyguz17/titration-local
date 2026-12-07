# Validation 05 · Recent opens a conversation, and the top bar names it

Feature: `conversation-page` · Epic: `03-start-and-conversation-page` · Ticket: `05-recent-and-title`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200.

## Preconditions

- The browser window is 1440 px wide and the menu is expanded. "The menu" is the element with `data-slot="sidebar"`; "Recent" is its section labelled "Recent". "Disabled" means `aria-disabled="true"` or the `disabled` attribute. "The title" is the text of the element with `data-slot="topbar-title"` in the top bar (the `header` right of the menu); "no title" means that element is absent or empty.
- This validation creates its own conversation (step 2), with a real question. "MY ROW" is the row of Recent whose `href` is `/conversations/ID` (ID noted in step 2).
- Other validators create conversations on the same stack at the same time and Recent shows only the five that changed last. Nothing here depends on the other rows or on their order. If MY ROW is no longer in Recent when a step needs it, open ADDRESS (noted in step 2), type "And how many of them are women?" in the text box "Message to the Assistant", press Enter, wait up to 120 s for a second line starting with "Worked for", and continue: the conversation is again the newest.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/ and wait up to 30 s for the text box named "Message to the Assistant". Inspect Recent and the top bar | No row of Recent carries `aria-current="page"`; every row shown is a link whose `href` starts with `/conversations/` and none is disabled; "See all" is a link to `/conversations` (the conversations list shipped on main with pull request 393); the top bar shows no title |
| 2 | Type "How many patients do we have in our data?" in the text box and press Enter. Wait up to 30 s for the address to change | The address is `http://localhost:5474/conversations/<id>`. Note it as ADDRESS and the `<id>` as ID |
| 3 | Wait up to 120 s for a text that starts with "Worked for" in the main region, then, without reloading, inspect Recent | MY ROW exists; it is a link whose `href` is `/conversations/ID`; it carries `aria-current="page"`; no other row of Recent carries it |
| 4 | Read the title | It is not empty and equals the text of MY ROW |
| 5 | Click "Tasks" in the menu | The address becomes `/tasks`; MY ROW does not carry `aria-current="page"` and no other row of Recent does; the top bar shows no title |
| 6 | Click MY ROW and wait up to 30 s for the question | The address is ADDRESS; the main region shows the question "How many patients do we have in our data?" and a line starting with "Worked for"; MY ROW carries `aria-current="page"`; the title equals the text of MY ROW |
| 7 | Reload the page and wait up to 30 s for the question | The address is ADDRESS; the question "How many patients do we have in our data?" is shown; MY ROW carries `aria-current="page"`; the title equals the text of MY ROW |
| 8 | Click "New conversation" in the menu | The address becomes http://localhost:5474/; no row of Recent carries `aria-current="page"`; the top bar shows no title |
| 9 | Click "See all" | The address becomes `http://localhost:5474/conversations`; the menu and the top bar are shown |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Conversations cannot be deleted from the product yet; the one created here stays on the slot's volume.

```sh
nothing
```
