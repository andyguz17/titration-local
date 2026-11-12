# Validation 04 · The note under the starters title

Feature: `home-assistant-actions` · Epic: `02-ask-from-home` · Ticket: `04-changes-note-copy`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400, HFS http://localhost:5570, HIE http://localhost:5571.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints `200` and `curl -s http://localhost:3400/health` contains `"mcp":"available"`.

## Preconditions

- The literal prefix `PRE` for offline steps: `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. Run it in `/home/andres/Helios/titration/.claude/worktrees/home-assistant-actions`.
- Browser 1440 × 900 (Playwright MCP, or the driver script the orchestrator provides). "Wait" means until the composer shows `Send` again (up to 180 s).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5574; click `Ask` in the page head | Under `Ask about this page` the text reads exactly `Answers stay here. Changes wait for your approval in this Conversation.` |
| 2 | `grep -rn "appear in the page as proposals\|comes back as a proposal" apps/web/src packages/ui/src | wc -l` in the worktree | `0` |
| 3 | `PRE pnpm --filter @titration/web test` | Exit 0; no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
