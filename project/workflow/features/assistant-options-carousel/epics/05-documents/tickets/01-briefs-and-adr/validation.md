# Validation 01 · The earlier briefs and their pictures

Feature: `assistant-options-carousel` · Epic: `05-documents` · Ticket: `01-briefs-and-adr`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel.
```

Ready when: the folder exists and `node_modules` is in it.

## Preconditions

- None.

## Steps

In the table `\|` stands for the character `|`.

| # | Do | Expect |
|---|---|---|
| 1 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel && grep -n "None of these?\|two columns\|Add these\|page dots" docs/modules/02-analysis/assistant-options/brief.md docs/modules/02-analysis/assistant-more-options/brief.md docs/modules/02-analysis/assistant-options-non-chart/brief.md` | no line, or only lines that say these left the product (the line itself contains "left", "removed", "no longer" or "replaced") |
| 2 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel && grep -lc "assistant-options-carousel" docs/modules/02-analysis/assistant-options/brief.md docs/modules/02-analysis/assistant-more-options/brief.md docs/modules/02-analysis/assistant-options-non-chart/brief.md \| wc -l` | 3 |
| 3 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel && ls docs/modules/02-analysis/assistant-more-options/reference/ ; grep -rn "Options-More-First" docs/modules \| wc -l` | the folder has no `Options-More-First.png`; the count is 0 |
| 4 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel && python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first \| grep -v " OK$"` | one line that starts with "canvas:" and nothing else |
| 5 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel && grep -n "Status: built" docs/modules/02-analysis/assistant-options-carousel/brief.md \| wc -l ; grep -n "assistant-options-carousel" docs/modules/02-analysis/README.md \| grep -c "built"` | 1 and 1 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
