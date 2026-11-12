# Validation 02 · Head Ask and row Ask on Home

Feature: `home-assistant-actions` · Epic: `02-ask-from-home` · Ticket: `02-home-ask-buttons`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400, HFS http://localhost:5570, HIE http://localhost:5571.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints `200` and `curl -s http://localhost:3400/health` contains `"mcp":"available"`.

## Preconditions

- The literal prefix `PRE` for offline steps: `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. Run it in `/home/andres/Helios/titration/.claude/worktrees/home-assistant-actions`.
- `H` means `-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor'`.
- Browser 1440 × 900 (Playwright MCP, or the driver script the orchestrator provides). "Wait" means until the composer shows `Send` again (up to 180 s).
- A failed scheduled run of Pending Tests · Riverside. `PSQL` means `docker exec $(docker ps -q --filter publish=5832) psql -U postgres -d titration -c`. Run `PSQL "update analysis_schedules set next_fire_at = now() where analysis_id='pending-tests-riverside'"`, then poll `curl -s H http://localhost:5562/analyses/pending-tests-riverside/runs` every 10 s until the newest run is `failed` with trigger `schedule` (up to 3 minutes). This ticket shares that row with `01-home-tools/02`, `02-ask-from-home/02` and `03-home-commands-and-re-run/02`: the orchestrator runs these four one at a time.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5574; click the button `Ask` in the page head | The Assistant panel opens; the composer shows a token reading `Home`; the starters include `What needs me?` |
| 2 | Close the panel; hover the row whose title is `Monday run of Pending Tests · Riverside failed`; click its Ask icon | The panel opens; the token reads `Monday run of Pending Tests · Riverside failed`; the title reads `Ask about this row`; the three starters read `What is this?`, `Why does it need me?`, `What can I do about it?` |
| 3 | Send `Why?`; wait | The answer contains `Riverside` |
| 4 | Close the panel; click `Open run` on the same row | The URL contains `/analyses/pending-tests-riverside/runs/run_` |
| 5 | `PRE pnpm --filter @titration/web test` | Exit 0; no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
