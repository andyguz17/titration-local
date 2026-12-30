# Validation 01 · The corner and the shadow of the standard

Feature: `ui-standard-buttons` · Epic: `01-standard-button` · Ticket: `01-corner-and-shadow-tokens`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900, Storybook http://localhost:6906.

Ready when: `GET http://localhost:6074` answers 200.

## Preconditions

- A playbook that is not installed is listed on Playbooks (the stack's samples provide one). If none is listed, the step that needs it fails.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6074. Run the probe: one `browser_evaluate` call whose function is the whole content of `/home/andres/Helios/titration/.claude/workflow/features/ui-standard-buttons/probe.js` | `buttons` is not empty; every entry has `corner` 4 (or less); `shadows` has no entry whose name starts with `button[button]` or `a[button]` |
| 2 | Click Playbooks in the menu, then open a playbook that is not installed. Run the probe again | Every entry of `buttons` has `corner` 4 or less; no button in `shadows` |
| 3 | One `browser_evaluate`: find the button whose text is exactly `Install` nearest the title and return its computed `backgroundColor`, `color`, `boxShadow` and `borderRadius` | `backgroundColor` is an opaque colour that is neither white nor transparent; `boxShadow` is `none`; `borderRadius` is `4px` |
| 4 | Hover that Install button, then one `browser_evaluate` returning its `boxShadow` | `none` |
| 5 | Go back to the list of Playbooks. Hover `New playbook`, then one `browser_evaluate` returning its `borderTopWidth`, its `borderTopColor` and the `borderTopColor` it had before the hover (move the pointer away, read, hover again, read) | `borderTopWidth` is `1px`; the two colours differ |
| 6 | Switch to the dark theme with the theme toggle in the top bar. Run the probe | Every entry of `buttons` has `corner` 4 or less; no button in `shadows`. Switch back to the light theme afterwards |
| 7 | Open `http://localhost:6906/index.json`, take every story id that starts with `components-button--` or `components-iconbutton--`, and for each open `http://localhost:6906/iframe.html?id=<id>&viewMode=story` and run the probe | For every story: `corners` is empty and `shadows` is empty |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
