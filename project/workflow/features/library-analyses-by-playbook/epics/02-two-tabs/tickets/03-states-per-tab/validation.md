# Validation 03 · The states of each tab

Feature: `library-analyses-by-playbook` · Epic: `02-two-tabs` · Ticket: `03-states-per-tab`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5762/library` prints `200`.

## Preconditions

- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `LIB` stands for `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0203`. Type it in full. It makes and reads test data; run `python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py` without arguments to see what it does. A line that starts `step 0 failed` is a fail of the step that ran it.
- Run `LIB new` once, before step 1. It prints a name, called N below. Other validators work in the same Library, so every list is narrowed with the search, as the steps say.
- `PRE` stands for this literal prefix, with `/home/andres/Helios/titration/.claude/worktrees/library-analyses-by-playbook` as the working directory: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- The empty, loading and error states cannot be made by hand on a shared stack; step 5 runs the tests that hold them. Tests live in a `describe` named `library states`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5774/library, type `zzqx-none` in the search | `No analysis matches this search`; `Nothing saved has “zzqx-none” in its name, its playbook or its owner.`; a button `Clear search`; both tabs read `0` |
| 2 | Pick the tab Reports | `No report matches this search`, the same sentence and `Clear search` |
| 3 | Press `Clear search` | The field is empty and reports are listed |
| 4 | Type N followed by ` report one`, then pick Analyses | `No analysis matches this search`; the tab Reports reads `1` |
| 5 | `PRE pnpm --filter @titration/web exec vitest run src/pages/library -t "library states" --reporter=verbose 2>&1 \| tail -25` | Exit code 0; passed tests whose names hold `empty Analyses`, `empty Reports`, `first read` and `could not be read` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step.

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/lib.py v0203 clean
```
