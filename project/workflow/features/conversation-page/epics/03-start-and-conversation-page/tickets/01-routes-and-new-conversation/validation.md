# Validation 01 · The routes of Start and of a conversation, and New conversation

Feature: `conversation-page` · Epic: `03-start-and-conversation-page` · Ticket: `01-routes-and-new-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200.

## Preconditions

- The browser window is 1440 px wide and the menu is expanded. "The menu" is the element with `data-slot="sidebar"`. "Disabled" means `aria-disabled="true"` or the `disabled` attribute.
- No data is needed. Other validators use the same stack at the same time: nothing here depends on which conversations exist.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/ and wait up to 30 s for a text box named "Message to the Assistant" | The address stays `/`; the menu is shown; the main region has a heading that starts with "Good morning", "Good afternoon" or "Good evening"; the texts "Needs you", "Pick up" and "Coming up" appear nowhere on the page |
| 2 | Read the list of network requests of the page | One of them is a GET whose address contains `/catalog?page=conversation`; none contains `page=home` |
| 3 | Open http://localhost:5474/tasks and inspect the row "New conversation" of the menu | It is a link whose `href` is `/`; it is not disabled; it shows the hint "Ctrl N" |
| 4 | Click "New conversation" | The address becomes http://localhost:5474/ and the text box "Message to the Assistant" is shown |
| 5 | Open http://localhost:5474/tasks, click an empty part of the main region so no field has focus, and press Control+N | The address becomes http://localhost:5474/ |
| 6 | Open http://localhost:5474/tasks and click the brand at the top of the menu (the link whose accessible name starts with "Titration") | The address becomes http://localhost:5474/ |
| 7 | Open http://localhost:5474/conversations/00000000-0000-4000-8000-000000000000 | The address stays as typed; the menu and the top bar (`header` right of the menu) are shown; the main region is not empty |
| 8 | Open http://localhost:5474/tasks, then http://localhost:5474/data/sources, then http://localhost:5474/analyses, then http://localhost:5474/admin | Tasks, Sources and Analyses each open with a non-empty main region and their address unchanged; `/admin` becomes `/admin/credentials` |
| 9 | Run `grep -c "/conversations/:id" /home/andres/Helios/titration/.claude/worktrees/conversation-page/docs/decisions/0013-web-app-architecture.md` | Prints a number greater than 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
