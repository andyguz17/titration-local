# Validation 03 · ⌘Enter on the Ask bar's task row

Feature: `tasks-assistant` · Epic: `04-entry-points` · Ticket: `03-ask-bar-mod-enter`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200` and `curl -s http://localhost:3200/health` contains `"mcp":"available"`.

## Preconditions

- `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh"` (test helper: `new "<line>" [dueOn] [reference json]`, `field <id> '<python over d>'`, `ids <status> <text>`, `tomorrow`, `close <text>`).
- Browser 1440 × 900. The Assistant panel is `aside[aria-label=Assistant]`. "Wait" means until the composer shows `Send` again (up to 180 s). Each step that types to the Assistant types the quoted text exactly and presses Enter.
- The person of the Organization is Maya Okafor.
- The literal prefix `PRE` for the offline step: `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`; run it in `/home/andres/Helios/titration/.claude/worktrees/tasks-assistant`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/analyses`; press Control+K; type `task: VAL0403 review the list` | The group "Create a task" shows with an enabled row "Do it with the assistant" |
| 2 | Press Control+Enter | The Ask bar is closed; the Assistant panel is open and shows a turn containing "VAL0403 review the list" |
| 3 | Wait for the button `Accept 1 task`; click it; wait; then `ID=$($TS ids open VAL0403); $TS field $ID "(d['origin']['kind'], d['reference'] is not None)"` | `('assistant', True)` |
| 4 | `PRE pnpm --filter @titration/web test` | Exit 0; passing tests in `Palette.tasks` whose names contain `assistant` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh close VAL0403
```
