# Validation 01 · Boards: options inside the analysis

Feature: `assistant-options` · Epic: `01-design-fold` · Ticket: `01-boards-in-place`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-options.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/assistant-options status` answers.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -c 'Back to the analysis' docs/design/mockups/conversation-first/project/Options.dc.html` | `0` |
| 2 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -o 'not in the analysis yet\|>Cancel<\|Add the 2 chosen\|Drawn with your data. Hover a chart to read its values.' docs/design/mockups/conversation-first/project/Options.dc.html \| sort -u \| wc -l` | `4` |
| 3 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -c 'Version 2' docs/design/mockups/conversation-first/project/Options-Chosen.dc.html && grep -c 'px-opts' docs/design/mockups/conversation-first/project/Options-Cancelled.dc.html` | first number 1 or more, second `0` |
| 4 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -l 'pp-choose' docs/design/mockups/conversation-first/project/*.dc.html \| wc -l` | `0` |
| 5 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && python3 -c "import json;c=json.load(open('docs/design/mockups/conversation-first/project/canvas.json'));print('Options-Chosen.dc.html' in c['boards'], 'Options-Cancelled.dc.html' in c['boards'], c['boards']['Options-Precise.dc.html']['title'][:3])"` | `True True A23` |
| 6 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -c 'Back to the analysis returns to it' docs/design/mockups/conversation-first/gen/after_demo/block6.py` | `0` |
| 7 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && git diff --stat origin/main -- docs/design/mockups/conversation-first/project/Options-More.dc.html docs/design/mockups/conversation-first/project/Options-Filters.dc.html \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
