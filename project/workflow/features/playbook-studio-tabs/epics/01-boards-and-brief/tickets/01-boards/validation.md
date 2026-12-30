# Validation 01 · The boards of the studio

Feature: `playbook-studio-tabs` · Epic: `01-boards-and-brief` · Ticket: `01-boards`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-studio-tabs.
```

Ready when: `ls /home/andres/Helios/titration/.claude/worktrees/playbook-studio-tabs/package.json` prints the path.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `P` stands for `docs/design/mockups/conversation-first/project`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first \| head -1`; the same command alone | The first line holds `order ok: True`. The exit code is 1, as on `main`: the only lines with a problem are the four `not in canvas.json` of Library, Playbooks, Studio-About and Studio; any other problem line is a failure |
| 2 | `ls P/Studio-More-Open.dc.html P/Studio-More-Picked.dc.html P/Studio-Draft-Changes.dc.html` | Three paths |
| 3 | `grep -lE 'Version [2-9]([^.0-9]\|$)\|its next version' P/Studio*.dc.html P/Loader-Studio.dc.html \| wc -l` | `0` |
| 4 | `grep -c 'Version 1.0.0 · draft' P/Studio-Tabs.dc.html P/Studio-Switch.dc.html`; `grep -c 'People get your changes when you publish' P/Studio-Tabs.dc.html` | `1` or more for each |
| 5 | `grep -c 'Send-out tests' P/Studio-More-Open.dc.html`; `grep -c 'Follow-up documented' P/Studio-More-Picked.dc.html`; `grep -c '3 more' P/Studio-More-Picked.dc.html` | `1` or more for each |
| 6 | `grep -c '1.1.0 · draft' P/Studio-Draft-Changes.dc.html`; `grep -c '1.0.0' P/Studio-Draft-Changes.dc.html` | `1` or more for each |
| 7 | Run `python3 -I docs/design/mockups/conversation-first/gen/patch_base.py`, `python3 -I docs/design/mockups/conversation-first/gen/build_all.py`, then `git diff docs/design/mockups/conversation-first/ \| md5sum`; run the three again | The two checksums are equal |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
nothing
```
