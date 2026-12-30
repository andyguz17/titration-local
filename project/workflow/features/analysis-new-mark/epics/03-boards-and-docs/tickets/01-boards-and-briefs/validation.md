# Validation 01 · Board A9, the briefs and the pending rows

Feature: `analysis-new-mark` · Epic: `03-boards-and-docs` · Ticket: `01-boards-and-briefs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-new-mark, every command with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.
```

Ready when: `git status` answers in that folder.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first/project > /dev/null; echo $?` | `0` |
| 2 | `grep -c 'px-new-a__tag">New in version 2<' docs/design/mockups/conversation-first/project/Artifact-Version-Auto.dc.html; grep -c '1 new in this version' docs/design/mockups/conversation-first/project/Artifact-Version-Auto.dc.html` | `1` or more, twice |
| 3 | `grep -c 'px-new-b' docs/design/mockups/conversation-first/project/conversation-first.css` | `0` |
| 4 | `git log -1 --format=%cd --date=short -- docs/modules/02-analysis/analysis-new-mark/reference/Artifact-Version-Auto.png` | `2026-12-15` or later |
| 5 | `grep -n -i -E 'orb\|Seen\|more new component' docs/modules/02-analysis/analysis-artifact/brief.md docs/modules/02-analysis/analysis-versions/brief.md` and read each line printed | No line states the orb, the dots, Seen or the foot button as what the product does today; any line left says they were retired by `analysis-new-mark` |
| 6 | `grep -n -E '^\| (262\|319\|320\|334\|335) ' docs/design/05-pending.md` and read the five rows | 262 ends in done with a date; 319 does not name A9 or `Artifact-Version-Auto`; 320 does not name "2 new in this version"; 334 ends in open; 335 ends in done |
| 7 | `grep -c 'Artifact-Version-Auto\|A9' docs/design/03-artifacts.md` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
