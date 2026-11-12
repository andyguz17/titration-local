# Validation 01 · A Home row as context of the Conversation

Feature: `home-assistant-actions` · Epic: `02-ask-from-home` · Ticket: `01-attention-row-context`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400, HFS http://localhost:5570, HIE http://localhost:5571.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints `200` and `curl -s http://localhost:3400/health` contains `"mcp":"available"`.

## Preconditions

- The literal prefix `PRE` for offline steps: `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. Run it in `/home/andres/Helios/titration/.claude/worktrees/home-assistant-actions`.
- `H` means `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor'`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s 'http://localhost:3400/catalog?page=home&selection=attention-row' H` | Status 200; the JSON contains the three texts `What is this?`, `Why does it need me?`, `What can I do about it?` |
| 2 | `curl -s 'http://localhost:3400/catalog?page=home' H` | Status 200; the JSON does not contain `Why does it need me?` |
| 3 | `PRE pnpm --filter ./services/assistant test` | Exit 0; no failed test; at least one passing test whose name mentions `attention-row` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
