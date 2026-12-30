# Validation 02 · An image the person attaches reaches the Assistant itself

Feature: `analysis-page-craft` · Epic: `04-assistant-sight` · Ticket: `02-attached-image-reaches-assistant`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

## Preconditions

- No playbook is installed for the Organization (a fresh slot has none).
- A PNG exists at `/tmp/reference.png`: `python3 -c "import base64;open('/tmp/reference.png','wb').write(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=='))"`
- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-page-craft` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5774, start a new Conversation, attach `/tmp/reference.png`, type `Describe the colours of the attached image in one sentence` and send | The answer ends and speaks about the image; it does not say it cannot see it |
| 2 | `grep '"assistant.model"' /home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/stack.log \| tail -5 \| grep -c -E 'imageCount"*:[1-9]'` | 1 or more |
| 3 | Offline: `pnpm --filter @titration/assistant test 2>&1 \| tail -5` | Every test passed, none failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/reference.png
```
