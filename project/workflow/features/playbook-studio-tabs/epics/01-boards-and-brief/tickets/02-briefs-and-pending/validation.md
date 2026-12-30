# Validation 02 · Briefs and registry

Feature: `playbook-studio-tabs` · Epic: `01-boards-and-brief` · Ticket: `02-briefs-and-pending`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-studio-tabs.
```

Ready when: `ls /home/andres/Helios/titration/.claude/worktrees/playbook-studio-tabs/package.json` prints the path.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c '^\| 2026-12-15 ' docs/design/modules/12-playbooks/brief.md`; `grep '^\| 2026-12-15 ' docs/design/modules/12-playbooks/brief.md \| grep -c 'draft'` | `1` or more for each |
| 2 | `grep -rlE 'its next version\|Version [2-9] of the playbook' docs/modules/12-playbooks docs/modules/00-shell/loader-always-centred \| wc -l` | `0` |
| 3 | `grep -cE 'Studio-More-Open\|Studio-More-Picked\|Studio-Draft-Changes' docs/modules/12-playbooks/playbook-studio-tabs/brief.md` | `3` or more |
| 4 | `ls docs/modules/12-playbooks/playbook-studio-tabs/reference/` | Five pictures: `Studio-Tabs.png`, `Studio-Switch.png`, `Studio-More-Open.png`, `Studio-More-Picked.png`, `Studio-Draft-Changes.png` |
| 5 | `grep -c '^\| 34[456] ' docs/design/05-pending.md` | `3` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
nothing
```
