# Validation 01 · Remove the dock and the palette

Feature: `conversation-page` · Epic: `05-retire-dock-ask-palette-home` · Ticket: `01-remove-dock-and-palette`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and the page shows the composer of Start.

## Preconditions

- The browser window is 1440 px wide. "The menu" is the element with `data-slot="sidebar"`; "the top bar" is the `header` of the page.
- `GONE` is this expression, evaluated in the page; it counts what must not exist:

```js
() => document.querySelectorAll('[data-slot="assistant-panel"],[data-slot="ask-field"],[data-slot="command"],[data-slot="command-palette-ask"],[data-slot="selection-toolbar"],[data-slot="conversation-list"],[role="dialog"]').length
```

- `DOCK_KEYS` is this expression; it counts the storage keys of the dock:

```js
() => Object.keys(localStorage).filter((key) => key.startsWith("titration.assistant.dock")).length
```

- Other validations use the same stack at the same time. Nothing here depends on what they create.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/ and wait up to 60 s for the text box with the placeholder "Ask about your lab, or say what you want to make". Evaluate `() => { Object.keys(localStorage).filter((key) => key.startsWith("titration.assistant.dock")).forEach((key) => localStorage.removeItem(key)); return true; }`, reload the page and wait up to 60 s for the same text box | The text box shows; the menu shows "New conversation" and it is not disabled |
| 2 | Evaluate `GONE` | `0` |
| 3 | Open http://localhost:5474/tasks and wait up to 60 s for the heading "Tasks". Click the heading "Tasks" so no field has the focus, press Control+K, wait 1 s, evaluate `GONE` | `0`; the address is still http://localhost:5474/tasks |
| 4 | Press Control+J, then Control+I, wait 1 s, evaluate `GONE` | `0`; the address is still http://localhost:5474/tasks |
| 5 | Press `?` (Shift+/), wait 1 s, evaluate `GONE` | `0`; the address is still http://localhost:5474/tasks |
| 6 | Press `g` then `h`; wait 2 s; press `g` then `a`; wait 2 s; press `g` then `r`; wait 2 s | The address is still http://localhost:5474/tasks after each pair |
| 7 | Press Control+B, look at the menu, press Control+B again | After the first press the menu is a rail (the text "Tasks" is not visible in the menu and a control named "Expand menu" is at its foot); after the second it is full again with "Collapse menu" |
| 8 | Press Control+N and wait up to 30 s for the text box of step 1 | The address is http://localhost:5474/ |
| 9 | Click the avatar button at the right end of the top bar | A menu opens that shows the person's name and "Sign out"; the text "Keyboard shortcuts" is nowhere in it. Press Escape to close it |
| 10 | Open http://localhost:5474/data/sources, wait up to 60 s for the heading "Sources", evaluate `GONE` | `0` |
| 11 | Click "New conversation" in the menu and wait up to 30 s for the text box of step 1. Type "How many patients do we have?" in it and press Enter. Wait up to 60 s for the address to change | The address is http://localhost:5474/conversations/ followed by an id; the text "How many patients do we have?" shows in the page |
| 12 | Evaluate `GONE` on that conversation page | `0`; a text box for the next message is in the page, at the foot of the conversation |
| 13 | Evaluate `DOCK_KEYS` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). The conversation of step 11 cannot be removed from the product yet; it stays in Recent.

```sh
nothing (leave the menu expanded)
```
