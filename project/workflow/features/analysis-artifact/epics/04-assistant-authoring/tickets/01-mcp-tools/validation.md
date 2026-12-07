# Validation 01 · The tools of a page analysis

Feature: `analysis-artifact` · Epic: `04-assistant-authoring` · Ticket: `01-mcp-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $A/capabilities "${H[@]}" > /tmp/aa-cap.json; for t in titration_create_page_analysis titration_get_page_analysis titration_write_calculation titration_delete_calculation titration_write_page titration_run_calculation; do grep -c "\"$t\"" /tmp/aa-cap.json; done` | Six lines, each `1` or more |
| 2 | `grep -oiE '"[a-z_]*block[a-z_]*"' /tmp/aa-cap.json \| sort -u` | No output |
| 3 | `for t in titration_run_analysis titration_re_run titration_save_version titration_publish_version titration_create_analysis titration_create_analysis_from_template titration_create_analysis_from_data titration_create_folder; do grep -c "\"$t\"" /tmp/aa-cap.json; done` | Eight lines, each `0` |
| 4 | `python3 -c "import json;d=json.load(open('/tmp/aa-cap.json'));s=json.dumps(d);import re;print([ (m.group(1)) for m in re.finditer(r'titration_(get_page_analysis\|run_calculation)', s)][:2])"` and read in `/tmp/aa-cap.json` the entries of `titration_get_page_analysis`, `titration_run_calculation` and `titration_write_page` | The first two are marked read-only; `titration_write_page` is not |
| 5 | `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/mcp test` run in /home/andres/Helios/titration/.claude/worktrees/analysis-artifact | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
