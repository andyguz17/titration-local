# Validation 01 · Folder tabs in the library

Feature: `playbook-studio-tabs` · Epic: `02-tabs` · Ticket: `01-folder-tabs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-studio-tabs.
```

Ready when: `ls /home/andres/Helios/titration/.claude/worktrees/playbook-studio-tabs/package.json` prints the path.

## Preconditions

- `PRE` stands for this literal prefix, with `/home/andres/Helios/titration/.claude/worktrees/playbook-studio-tabs` as the working directory: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- Inside the table a pipe is written `\|`; type it as a plain pipe.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PRE pnpm --filter @helios/ui exec vitest run -t "folder tabs: shows four and puts the rest under N more" --reporter=verbose 2>&1 \| tail -15` | Exit code 0; the test is listed as passed, none failed |
| 2 | `PRE pnpm --filter @helios/ui exec vitest run -t "folder tabs: an item picked from the menu takes the fourth place" --reporter=verbose 2>&1 \| tail -15` | Exit code 0; the test is listed as passed, none failed |
| 3 | `PRE pnpm --filter @helios/ui check 2>&1 \| tail -5` | Exit code 0 |
| 4 | `grep -ci 'folder tab' .agents/skills/ui/SKILL.md` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
nothing
```
