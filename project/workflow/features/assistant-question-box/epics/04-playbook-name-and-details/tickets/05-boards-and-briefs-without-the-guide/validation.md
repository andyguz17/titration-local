# Validation 05 · Boards, briefs and ADR corrected: the Guide is not shown in Details

Feature: `assistant-question-box` · Epic: `04-playbook-name-and-details` · Ticket: `05-boards-and-briefs-without-the-guide`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. Design documents under `docs/` are what this ticket delivers and are read here.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/assistant-question-box.
```

Ready when: `ls docs/design/mockups/conversation-first/project/Studio-Details.dc.html` prints the path.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c -e "Guide for the Assistant" -e "Read the whole Guide" -e "assumed by the Assistant" docs/design/mockups/conversation-first/project/Studio-Details.dc.html` | Prints 0 |
| 2 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first; echo $?` | The last line is 0 |
| 3 | `[ docs/modules/12-playbooks/playbook-auto-name-and-details/reference/Studio-Details.png -nt docs/design/mockups/conversation-first/project/Studio-Details.dc.html ] && echo newer` | Prints newer |
| 4 | Open that picture | It shows Details with no field named "Guide for the Assistant" |
| 5 | `grep -rn -e "Read the whole Guide" -e "lives in Details" docs/modules docs/design/modules` | No line states it as what the product shows; any hit is inside a sentence that says it was replaced on 2026-12-17 |
| 6 | `grep -n "2026-12-17" docs/decisions/0038-playbooks-as-files-in-titration.md` | At least one line, about the Guide not being shown in Details |
| 7 | `grep -n "2026-12-1[7-9]\|2026-12-[23]" docs/design/03-artifacts.md \| grep -i -e "P8" -e "Studio-Details"` | At least one line |
| 8 | `grep -n "^| 361 |" docs/design/05-pending.md` | The row ends with a status that starts with "done" |
| 9 | `git status --short -- apps services packages` | Prints nothing |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
