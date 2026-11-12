# Validation 04 · The web's `/health` is the stack's

Feature: `health-version-and-fixes` · Epic: `03-service-health` · Ticket: `04-public-health-route`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262.
```

Ready when: `curl -s http://localhost:5274` answers 200.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/health-version-and-fixes`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w '%{http_code} %{content_type}\n' http://localhost:5274/health` | `200 application/json…` |
| 2 | `diff <(curl -s http://localhost:5274/health \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['service'], sorted(d['services']))") <(curl -s http://localhost:5262/health \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['service'], sorted(d['services']))") && echo same` | `same` |
| 3 | `grep -n 'respond /health' apps/web/Caddyfile; grep -c -E '^\s*(handle|handle_path|reverse_proxy).*health|health.*reverse_proxy' apps/web/Caddyfile` | The first command prints nothing; the second prints a number ≥ 1 |
| 4 | `sed -n '/^  web:$/,/^  seed:$/p' infra/compose/compose.yaml \| grep -E 'wget|curl'` | One line (the web's healthcheck command); it does not contain `/health` |
| 5 | `env POSTGRES_PASSWORD=x TITRATION_DB_PASSWORD=x INGEST_DB_PASSWORD=x HFS_DB_PASSWORD=x HIE_DB_PASSWORD=x ASSISTANT_DB_PASSWORD=x DOCKER_GID=999 docker compose -f infra/compose/compose.yaml config >/dev/null && echo ok` (placeholder values only satisfy the required-variable checks) | `ok` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
