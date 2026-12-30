# Validation 01 · A folder tab with its count

Feature: `library-analyses-by-playbook` · Epic: `02-two-tabs` · Ticket: `01-tab-with-count`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook.
```

Ready when: `ls /home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook/package.json` prints the path.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `PRE` stands for this literal prefix, with `/home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook` as the working directory: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PRE pnpm --filter @helios/ui exec vitest run -t "folder tabs: shows the count of a tab, zero included" --reporter=verbose 2>&1 \| tail -15` | Exit code 0; the test is listed as passed, none failed |
| 2 | `PRE pnpm --filter @helios/ui check 2>&1 \| tail -5` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
nothing
```
