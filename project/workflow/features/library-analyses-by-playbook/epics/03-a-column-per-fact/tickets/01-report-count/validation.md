# Validation 01 · How many reports an analysis has

Feature: `library-analyses-by-playbook` · Epic: `03-a-column-per-fact` · Ticket: `01-report-count`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5762/library` prints `200`.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `LIB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0301`. Type it in full. It makes and reads test data; run `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py` without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- Run `LIB new` once, before step 1. It prints a name, called N below. Other validators work in the same Library, so every list is narrowed with the search, as the steps say.
- `PRE` stands for this literal prefix, with `/home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook` as the working directory: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. The suite of step 4 starts its own database container; allow ten minutes.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `LIB get "/library?kind=analysis&q={N}" "sorted((i['title'].split(' ',3)[3], i['reportCount']) for i in d['items'])"` | `200`; `[('alpha one', 0), ('alpha two', 1), ('beta one', 2), ('free one', 0), ('free two', 0)]` |
| 2 | `LIB get "/library?kind=report&q={N}" "[i['reportCount'] for i in d['items']]"` | `200`; `[None, None, None]` |
| 3 | `LIB get "/analyses/{id:beta one}/used-in" "len(d)"` | `200`; `2` |
| 4 | `PRE dotnet test services/titration/Titration.Tests --filter "FullyQualifiedName~ListLibrary" 2>&1 \| tail -5` | Exit code 0, none failed |
| 5 | `PRE pnpm --filter @titration/mcp test 2>&1 \| tail -5` | Exit code 0, none failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0301 clean
```
