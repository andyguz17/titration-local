# Validation 02 · The Assistant's task tools accept a quote and a section

Feature: `tasks-page` · Epic: `01-task-passage` · Ticket: `02-assistant-tools-passage`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/tasks-page.
```

Ready when: the commands below can run.

## Preconditions

- `PRE` means the literal prefix `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PRE pnpm --filter @titration/mcp test 2>&1 \| tail -15` | The run ends without failed tests (a line with `Passed!` or `failed: 0`/`Failed: 0`) and exit code 0 |
| 2 | `grep -c "Quote" services/mcp/Titration.Mcp.Tests/TaskToolTests.cs` | A number of 1 or more |
| 3 | `grep -ci "quote" services/mcp/README.md` | A number of 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
