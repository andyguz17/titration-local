# Validation 01 · The code tools environment and its runner

Feature: `code-editor-assist` · Epic: `02-code-service-format` · Ticket: `01-code-tools-environment`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200.

## Preconditions

- none

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "^name = \"ruff\"\|^name = \"sqlparse\"" services/titration/Titration.Infrastructure/CodeTools/uv.lock` | 2 |
| 2 | `grep -c "^name = \"pandas\"\|^name = \"numpy\"" services/titration/Titration.Infrastructure/CodeTools/uv.lock` | 0 |
| 3 | `git diff --stat origin/main -- services/titration/Titration.Infrastructure/Analyses/Runtime/pyproject.toml services/titration/Titration.Infrastructure/Analyses/Runtime/uv.lock` | prints nothing |
| 4 | `grep -c "code-tools" services/titration/Dockerfile apphost/apphost.cs .github/workflows/ci.yml` | each file reports 1 or more |
| 5 | `grep -ci "code tools" /home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/stack.log` | no line of that log contains both "code tools" and "missing" or "not available" (run `grep -i "code tools" ... | grep -ci "missing\|not available"` and expect 0) |
| 6 | `ls services/titration/Titration.Infrastructure/CodeTools/README.md` | the file exists |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
