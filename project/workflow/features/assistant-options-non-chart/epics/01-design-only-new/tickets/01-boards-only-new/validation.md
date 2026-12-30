# Validation 01 · Boards and briefs: only new things are offered

Feature: `assistant-options-non-chart` · Epic: `01-design-only-new` · Ticket: `01-boards-only-new`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart status` answers.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `python3 -I docs/design/mockups/conversation-first/gen/build_all.py` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart, then `git status --short docs/design/mockups` | the command ends with exit code 0 and `git status --short` prints nothing |
| 2 | Run `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first/project` | `Options-Filters` and `Options-Filters-Chosen` print OK; the only problem lines are 'not in canvas.json' for generator sources (`Library.dc.html`, `Playbooks.dc.html`, `Studio-About.dc.html`, `Studio.dc.html`) |
| 3 | `grep -c 'Add the 1 chosen' docs/design/mockups/conversation-first/project/Options-Filters.dc.html`, the same with `'Add all'`, with `'not in the analysis yet'` and with `'Say what you want instead'` | 1 or more for each |
| 4 | `grep -c 'On the page today\|New · \|Use the \|unchanged until you choose\|leaves the page' docs/design/mockups/conversation-first/project/Options-Filters.dc.html` | 0 |
| 5 | `ls docs/design/mockups/conversation-first/project docs/modules/02-analysis/assistant-options-non-chart/reference \| grep -c 'Options-Filters-Unticked'` and `grep -rc 'Options-Filters-Unticked' docs/design/mockups/conversation-first/project/canvas.json docs/design/modules/02-analysis/brief.md docs/modules/02-analysis/assistant-options-non-chart/brief.md docs/design/mockups/conversation-first/gen --include='*.py' --include='*.json' --include='*.md'` | 0, and 0 for every file |
| 6 | `grep -c 'Version 2' docs/design/mockups/conversation-first/project/Options-Filters-Chosen.dc.html` and `grep -c 'You chose Period' ` on the same file | 1 or more, then 0 |
| 7 | `grep -n 'On the page today\|Use the N chosen\|Use the 4 chosen' docs/modules/02-analysis/assistant-options-non-chart/brief.md docs/design/modules/02-analysis/brief.md` | prints nothing, or every printed line is in a Decision log and says the idea was dropped on 2026-12-15 |
| 8 | `tail -3 docs/design/05-pending.md` and `grep -n '^\| 331 ' docs/design/05-pending.md` | the last row speaks of a control added by a choice that may land anywhere and is open; row 331 has no "something already on the page" |
| 9 | `ls docs/modules/02-analysis/assistant-options-non-chart/reference/` | lists `Options-Filters.png` and `Options-Filters-Chosen.png` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
