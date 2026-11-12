# Validation 01 · A confirmation that carries its presentation

Feature: `tasks-assistant` · Epic: `03-confirmation-card` · Ticket: `01-confirmation-presentation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/tasks-assistant.
```

Ready when: the folder exists. Every command carries this literal prefix (written `PRE` in the steps; `source` and `$PATH` are refused in a worktree session):

`env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PRE pnpm --filter @titration/assistant test` | Exit 0; no failed test; passing tests whose names contain `presentation` |
| 2 | `PRE pnpm --filter @titration/assistant check` | Exit 0 |
| 3 | `grep -c "presentation" /home/andres/Helios/titration/.claude/worktrees/tasks-assistant/services/assistant/README.md` | A number greater than 0 |
| 4 | `grep -rlc "Accept N tasks\|Accept 1 task" /home/andres/Helios/titration/.claude/worktrees/tasks-assistant/services/assistant/.agent/agents/ | wc -l` | A number greater than 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
