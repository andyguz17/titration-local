# Validation 03 · Titration's `/health` aggregates every service

Feature: `health-version-and-fixes` · Epic: `03-service-health` · Ticket: `03-aggregate-health`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py, Assistant enabled). Titration http://localhost:5262, hfs http://localhost:5270.
```

Ready when: `curl -s http://localhost:5262/health` answers 200 and `curl -s http://localhost:5270/health` answers 200.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/health-version-and-fixes`.

## Preconditions

- The stack has been up for at least one minute (every service has finished starting).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w '%{http_code} %{content_type} %{time_total}\n' http://localhost:5262/health` | `200 application/json…` and a total time under `3` seconds |
| 2 | `curl -s http://localhost:5262/health \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['status'], d['service'], d['version'], sorted(d['services']), 'runs' in d, [k for k in ('database','hfs','documents') if k in d])"` | `ok titration dev ['assistant', 'cds', 'database', 'documents', 'hfs', 'hie', 'ingest', 'mcp'] True []` |
| 3 | `curl -s http://localhost:5262/health \| python3 -c "import json,sys; s=json.load(sys.stdin)['services']; print({k: v['status'] for k, v in s.items()})"` | Every value is `ready` |
| 4 | `curl -s http://localhost:5262/health \| python3 -c "import json,sys; s=json.load(sys.stdin)['services']; print(s['hfs'].get('version'), s['ingest'].get('version'), s['assistant'].get('version'), s['mcp'].get('version'), 'version' in s['database'], 'version' in s['documents'])"` | `0.2.5 dev dev dev False False` (the first value equals the `version` that `curl -s http://localhost:5270/health` reports) |
| 5 | `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/titration test 2>&1 \| grep -E 'Passed!|Failed!|^ *Failed [A-Za-z]' \| tail -30` | Only `Passed!` lines |
| 6 | `cd services/titration && dotnet test --filter "FullyQualifiedName~Health" --list-tests -nologo 2>/dev/null \| grep -c -E 'aggregates every service as ready|unreachable service as unavailable|without a URL as not configured|omits version when the probed service has none'` | `4` |
| 7 | `grep -n '"services"' services/titration/README.md \| head -2` | At least one line (the README documents the new shape) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
