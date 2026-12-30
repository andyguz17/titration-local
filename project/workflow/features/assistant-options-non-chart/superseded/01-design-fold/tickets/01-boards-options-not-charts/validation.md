# Validation 01 · Boards and briefs: the choice for what is not a chart

Feature: `assistant-options-non-chart` · Epic: `01-design-fold` · Ticket: `01-boards-options-not-charts`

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
| 2 | Run `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first/project` | `Options-Filters`, `Options-Filters-Unticked` and `Options-Filters-Chosen` print OK; the only problem lines are 'not in canvas.json' for generator sources (`Library.dc.html`, `Playbooks.dc.html`, `Studio-About.dc.html`, `Studio.dc.html`) |
| 3 | `grep -c 'the page is unchanged until you choose\|Use the 4 chosen\|3 on the page today, 1 new chosen\|Say what you want instead' docs/design/mockups/conversation-first/project/Options-Filters.dc.html`, then `grep -c 'Back to the analysis\|filter by' ` on the same file | 1 or more, then 0 |
| 4 | `grep -c 'Hospital leaves the page\|Use the 3 chosen' docs/design/mockups/conversation-first/project/Options-Filters-Unticked.dc.html` and `grep -c 'Version 2\|Sent out and in house' docs/design/mockups/conversation-first/project/Options-Filters-Chosen.dc.html` | 1 or more for each |
| 5 | `grep -rl 'pf-choose\|pf-leave' docs/design/mockups/conversation-first/project` | prints nothing |
| 6 | `grep -n 'Options-Filters-Unticked\|Options-Filters-Chosen' docs/design/mockups/conversation-first/project/canvas.json docs/design/modules/02-analysis/brief.md` | at least one line from each file for each board |
| 7 | `grep -c 'leaves the page' docs/modules/02-analysis/assistant-options-non-chart/brief.md` and `grep -c 'Back to the analysis' ` on the same file | 1 or more, then 0 |
| 8 | `ls docs/modules/02-analysis/assistant-options-non-chart/reference/` | lists `Options-Filters.png`, `Options-Filters-Unticked.png` and `Options-Filters-Chosen.png` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
