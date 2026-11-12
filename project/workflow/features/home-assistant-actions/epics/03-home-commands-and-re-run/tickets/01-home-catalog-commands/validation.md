# Validation 01 · Home commands in the catalog

Feature: `home-assistant-actions` · Epic: `03-home-commands-and-re-run` · Ticket: `01-home-catalog-commands`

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

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s 'http://localhost:3400/catalog?page=home' H | python3 -c "import json,sys; d=json.load(sys.stdin); c=d['commands'] if isinstance(d,dict) else d; print(sorted((x['name'],x['policy']) for x in c if x['name'] in ('attention','fresh','re-run','open','explain')))"` | `[('attention', 'answers'), ('explain', 'answers'), ('fresh', 'answers'), ('open', 'does'), ('re-run', 'proposes')]` |
| 2 | `curl -s 'http://localhost:3400/catalog?page=home' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: viewer'` | The body does not contain `"re-run"`; it contains `"attention"` |
| 3 | `curl -s 'http://localhost:3400/catalog?page=analysis-editor' H` | The body does not contain `"attention"` nor `"fresh"` |
| 4 | Open http://localhost:5574; click `Ask` in the page head; type `/` in the composer | A menu shows `Answers here` with `/attention`, `/fresh`, `/explain`; `Proposes in the page` with `/re-run`; `Does now` with `/open` |
| 5 | `PRE pnpm --filter ./services/assistant test` | Exit 0; no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
