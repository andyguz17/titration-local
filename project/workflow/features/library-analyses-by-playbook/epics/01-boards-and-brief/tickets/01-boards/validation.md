# Validation 01 · The boards of the Library

Feature: `library-analyses-by-playbook` · Epic: `01-boards-and-brief` · Ticket: `01-boards`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook.
```

Ready when: `ls /home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook/package.json` prints the path.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `P` stands for `docs/design/mockups/conversation-first/project`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first \| head -1`; the same command alone | The first line holds `order ok: True`. The only lines with a problem are `not in canvas.json` of Library, Playbooks, Studio-About and Studio, as on `main`; any other problem line is a failure |
| 2 | `ls P/Library-By-Date.dc.html P/Library-Folded.dc.html P/Library-Reports-Empty.dc.html` | Three paths |
| 3 | `grep -L 'px-tabs--lib' P/Library-Empty.dc.html P/Library-No-Result.dc.html P/Library-Loading.dc.html P/Library-Error.dc.html P/Library-By-Date.dc.html P/Library-Folded.dc.html P/Library-Reports-Empty.dc.html \| wc -l` | `0` |
| 4 | `grep -c 'class="px-group"' P/Library-By-Date.dc.html`; `grep -c 'aria-expanded="false"' P/Library-Folded.dc.html` | `0`; `1` or more |
| 5 | `grep -c 'No reports yet' P/Library-Reports-Empty.dc.html`; `grep -c 'No analysis matches this search' P/Library-No-Result.dc.html` | `1` or more for each |
| 6 | Run `python3 -I docs/design/mockups/conversation-first/gen/patch_base.py`, `python3 -I docs/design/mockups/conversation-first/gen/build_all.py`, then `git diff docs/design/mockups/conversation-first/ \| md5sum`; run the three again | The two checksums are equal |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
nothing
```
