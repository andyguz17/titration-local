# Validation 01 · Boards and briefs: more options as pages

Feature: `assistant-more-options` · Epic: `01-design-fold` · Ticket: `01-boards-more-options`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/assistant-more-options status` answers.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `python3 -I docs/design/mockups/conversation-first/gen/build_all.py` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options, then `git status --short docs/design/mockups` | the command ends with exit code 0 and `git status --short` prints nothing |
| 2 | Run `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first/project` | `Options-More` and `Options-More-First` print OK; the only problem lines are 'not in canvas.json' for `Library.dc.html`, `Playbooks.dc.html`, `Studio-About.dc.html` and `Studio.dc.html` (generator sources, the same on main; the exit code is 1 because of them) |
| 3 | `grep -c 'Add these 3 + 2 chosen\|Options 2 of 2\|3 chosen\|not in the analysis yet\|Not possible with your data' docs/design/mockups/conversation-first/project/Options-More.dc.html` | a number of 1 or more; and `grep -c 'Back to the analysis\|options shown before' ` on the same file prints 0 |
| 4 | `grep -c 'Options 1 of 2\|Add these 4 + 1 chosen' docs/design/mockups/conversation-first/project/Options-More-First.dc.html` | 1 or more |
| 5 | `grep -rl 'pm-pager\|pm-dots\|pm-tray' docs/design/mockups/conversation-first/project` | prints nothing |
| 6 | `grep -n 'Options-More-First' docs/design/mockups/conversation-first/project/canvas.json docs/design/modules/02-analysis/brief.md` | at least one line from each file |
| 7 | `grep -c 'chevron' docs/modules/02-analysis/assistant-more-options/brief.md` and `grep -c 'Add these 3 + 2 chosen' docs/modules/02-analysis/assistant-more-options/brief.md` | 0, then 1 or more |
| 8 | `ls docs/modules/02-analysis/assistant-more-options/reference/` | lists `Options.png`, `Options-More.png` and `Options-More-First.png` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
