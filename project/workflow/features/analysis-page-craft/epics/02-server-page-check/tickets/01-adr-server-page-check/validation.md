# Validation 01 · Decision records for the server page check and free pages

Feature: `analysis-page-craft` · Epic: `02-server-page-check` · Ticket: `01-adr-server-page-check`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-page-craft, every command with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.
```

Ready when: `git status` works in the worktree.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls docs/decisions/0042-*.md \| wc -l` | `1` |
| 2 | `grep -c -E '^## (Context\|Decision\|Alternatives considered\|Consequences)' docs/decisions/0042-*.md` | `4` |
| 3 | `grep -c '0042' docs/decisions/README.md` | 2 or more |
| 4 | `for n in 0035 0014 0018 0020 0030 0041; do grep -l '2026-12-07.*0042\|0042.*2026-12-07' docs/decisions/$n-*.md; done \| wc -l` | `6` |
| 5 | `grep -c -i 'principle 8' docs/design/modules/02-analysis/brief.md` | 1 or more |
| 6 | `grep -E '^\| 280 ' docs/design/05-pending.md \| grep -c -i 'closed\|done'` | `1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
