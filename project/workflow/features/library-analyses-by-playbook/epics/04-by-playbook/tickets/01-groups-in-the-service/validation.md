# Validation 01 · The Library in the order of its groups

Feature: `library-analyses-by-playbook` · Epic: `04-by-playbook` · Ticket: `01-groups-in-the-service`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5762/library` prints `200`.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `LIB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0401`. Type it in full. It makes and reads test data; run `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py` without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- Run `LIB new` once, before step 1. It prints a name, called N below. Other validators work in the same Library, so every list is narrowed with the search, as the steps say.
- `PRE` stands for this literal prefix, with `/home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook` as the working directory: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. The suite of step 7 starts its own database container; allow ten minutes.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `LIB get "/library?kind=analysis&order=playbook&q={N}" "[(g['playbook'] and g['playbook'].split(' ')[-1], g['count']) for g in d['groups']]"` | `200`; `[('Alpha', 2), ('Beta', 1), (None, 2)]` |
| 2 | `LIB get "/library?kind=analysis&order=playbook&q={N}" "[i['title'].split(' ',3)[3] for i in d['items']]"` | `200`; `['alpha two', 'alpha one', 'beta one', 'free two', 'free one']` |
| 3 | `LIB get "/library?kind=analysis&order=playbook&limit=2&q={N}" "(len(d['items']), [g['count'] for g in d['groups']], d['nextCursor'] is not None)"` | `200`; `(2, [2, 1, 2], True)` |
| 4 | `LIB get "/library?kind=analysis&q={N}" "(d['groups'], [i['title'].split(' ',3)[3] for i in d['items']])"` | `200`; `(None, ['free two', 'alpha two', 'alpha one', 'beta one', 'free one'])` |
| 5 | `LIB get "/library?kind=report&order=playbook"`; `LIB get "/library?kind=analysis&order=name"` | Both print `400` and a body that holds `library-order-invalid` |
| 6 | `LIB uninstall`, then step 1 again | `uninstall 204` or `uninstall 200`; the same groups as in step 1 |
| 7 | `PRE dotnet test services/titration/Titration.Tests --filter "FullyQualifiedName~ListLibrary" 2>&1 \| tail -5` | Exit code 0, none failed; the tests of paging across groups and of the cursor of the other order are among them |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0401 clean
```
