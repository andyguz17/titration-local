# Validation 02 · The menu as drawn

Feature: `shell-frame` · Epic: `02-menu` · Ticket: `02-app-menu`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and the menu shows "New conversation".

## Preconditions

- The browser window is 1440 px wide. "The menu" is the element with `data-slot="sidebar"`. "Disabled" means `aria-disabled="true"` or the `disabled` attribute. If the menu starts as a rail (no visible "Tasks" text), press the "Expand menu" control first.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274/tasks and read the visible text of the menu's entries from top to bottom, leaving out the brand, the Recent section and its rows | In this order: "New conversation", "Search", "Library", "Playbooks", "Tasks", "Data", "Admin", and last the control "Collapse menu" |
| 2 | Search the menu for the texts "Home", "Analyses", "Reports", "CDS Hooks", "Sources", "Transforms", "Monitoring", "Work", "Explore", "Manage" | None is present as an entry or a group label |
| 3 | Inspect "New conversation", "Search", "Library" and "Playbooks" | All four are disabled |
| 4 | Click each of the four, then press Ctrl+N with the focus in the page | The address is still http://localhost:5274/tasks after every action |
| 5 | Read the Tasks entry | Its text is exactly "Tasks" with no digit; it is the current entry (`aria-current="page"` or `data-active="true"`) |
| 6 | Click "Data" | The address is /data/sources and "Data" is the current entry |
| 7 | Click "Admin" | The address is /admin/credentials and "Admin" is the current entry |
| 8 | Click "Collapse menu" | The text "Tasks" is no longer visible in the menu; a control named "Expand menu" is at the foot of the menu |
| 9 | Reload the page | The menu is still a rail with "Expand menu" |
| 10 | Click "Expand menu" | The full menu shows "Tasks" and "Collapse menu" again |
| 11 | Press Ctrl+B, then Ctrl+B again | After the first the menu is a rail; after the second it is full |
| 12 | Press the theme toggle in the top bar | `html` has the class `dark`; the menu still shows the entries of step 1 in the same order. Press the toggle again to return to light |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing (leave the menu expanded and the theme light)
```
