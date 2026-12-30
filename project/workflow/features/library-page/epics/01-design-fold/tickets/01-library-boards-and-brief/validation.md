# Validation 01 · Library boards and brief

Feature: `library-page` · Epic: `01-design-fold` · Ticket: `01-library-boards-and-brief`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/library-page.
```

Ready when: `ls docs/design/mockups/conversation-first/project/Library.dc.html` prints the path.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` | Exit 0; the first line says 82 boards; every board line ends `OK` |
| 2 | `ls docs/design/mockups/conversation-first/project/ \| grep -c '^Library'` | `5` |
| 3 | `grep -c '<th>Status</th>\|Updated, newest first\|Report ·' docs/design/mockups/conversation-first/project/Library.dc.html` | `0` |
| 4 | `grep -c 'disabled>Reports' docs/design/mockups/conversation-first/project/Library.dc.html` | `1` |
| 5 | `grep -c 'Nothing saved yet' docs/design/mockups/conversation-first/project/Library-Empty.dc.html` and `grep -c 'Clear search' docs/design/mockups/conversation-first/project/Library-No-Result.dc.html` and `grep -c 'The Library could not be loaded' docs/design/mockups/conversation-first/project/Library-Error.dc.html` | `1` each |
| 6 | `python3 -I docs/design/mockups/conversation-first/gen/patch_base.py` then `python3 -I docs/design/mockups/conversation-first/gen/build_all.py`, then `git status --porcelain docs/design/mockups/conversation-first/project` | Both exit 0; the status prints only files this ticket already changed (no new change after the run: run it twice and compare the two outputs, they are equal) |
| 7 | `grep -c '2026-12-07' docs/design/modules/11-library/brief.md` | 1 or more |
| 8 | `grep -n '^| 214 ' docs/design/05-pending.md` | The row mentions the Library closed on 2026-12-07 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
