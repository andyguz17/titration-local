# Validation 01 · Describe sources names the late sources

Feature: `home-assistant-actions` · Epic: `01-home-tools` · Ticket: `01-late-sources-in-describe-sources`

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
- A late source: in the web, Data › Sources, create a folder source named `late-check-0101` with "expect every" 1 minute; drop no file; wait until `curl -s http://localhost:5571/api/sources` shows it with `"state":"late"` (up to 4 minutes).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s H http://localhost:5562/home/sources` | Status 200; JSON has `lateSources` as an array containing `late-check-0101`; the fields present before (`lastDataAt`, the summary text) are still there |
| 2 | Open http://localhost:5574 | The data line under the greeting reads `Data as of …, N sources receiving` (or the no-data wording) with a `Sources` link; no error notice |
| 3 | `PRE pnpm --filter @titration/titration test -- --filter FullyQualifiedName~Home` | Exit 0; no failed test |
| 4 | `grep -c lateSources services/titration/openapi/titration.json` in the worktree | A number ≥ 1 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Remove the source `late-check-0101` in Data › Sources
```
