# Validation 02 · Briefs and registry

Feature: `library-analyses-by-playbook` · Epic: `01-boards-and-brief` · Ticket: `02-briefs-and-registry`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook.
```

Ready when: `ls /home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook/package.json` prints the path.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep '^\| 2026-12-15 ' docs/design/modules/11-library/brief.md \| grep -c 'By date'` | `1` or more |
| 2 | `grep -cE 'Library-By-Date\|Library-Folded\|Library-Reports-Empty' docs/modules/11-library/library-analyses-by-playbook/brief.md` | `3` or more |
| 3 | `ls docs/modules/11-library/library-analyses-by-playbook/reference/` | At least `Library-By-Playbook.png`, `Library-By-Date.png`, `Library-Folded.png` and `Library-Reports-Empty.png` |
| 4 | `grep '^\| 284 ' docs/design/05-pending.md \| grep -c '2026-12-15'` | `1` |
| 5 | `grep -c 'Library L1–L10' docs/design/03-artifacts.md` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
nothing
```
