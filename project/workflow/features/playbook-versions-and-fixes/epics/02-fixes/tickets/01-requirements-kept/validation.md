# Validation 01 · Requirement answers kept

Feature: `playbook-versions-and-fixes` · Epic: `02-fixes` · Ticket: `01-requirements-kept`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

## Preconditions

- No test data is made: the steps read the playbooks the release ships (six or more) and whatever other tickets add meanwhile.
- Shell preamble, typed once: `T=http://localhost:5762; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya')`.
- `timed <url>` stands for `curl -s -w '\n%{http_code} %{time_total}' "${H[@]}" <url> | python3 -c "import json,sys;b,m=sys.stdin.read().rsplit('\n',1);print(m,len(json.loads(b)['items']))"`: it prints the status, the seconds and the number of playbooks.
- Offline steps (7 and 8) run in `/home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes`, with this literal prefix in front of the command, written `PRE` below: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- In step 5 the click on Playbooks and the reading are one `browser_evaluate`, so nothing is read later than two frames after the click.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `timed $T/playbooks` (allow up to 180 s) | `200`; `6` or more playbooks |
| 2 | `timed $T/playbooks`. If the number of playbooks differs from step 1 (another ticket published one in between), run it again, at most three times, and judge the last run | `200` with a time under `1.0`; the same number of playbooks as the run before it |
| 3 | `timed "$T/playbooks?fresh=true"` (allow up to 180 s) | `200`; `6` or more playbooks |
| 4 | `timed $T/playbooks`, with the same repeat rule as step 2 | `200` with a time under `1.0` |
| 5 | Open `http://localhost:5774/playbooks` and wait (up to 60 s) until `document.querySelectorAll('[data-slot="list-detail-item"]').length` is 6 or more. Press `Library` in the menu and wait until the address is `/library`. Then one `browser_evaluate`: `async () => { document.querySelector('a[href="/playbooks"]').click(); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); return { path: location.pathname, rows: document.querySelectorAll('[data-slot="list-detail-item"]').length, loading: !!document.querySelector('[aria-label="Loading playbooks"]'), none: document.body.innerText.includes('No playbooks yet') }; }` | `path` starts with `/playbooks`; `rows` is 6 or more; `loading` is `false`; `none` is `false` |
| 6 | Wait until the `GET` to `/playbooks` the page made after step 5 has answered (network requests, up to 60 s), then read the page | The rows are still there (6 or more), the filter shows `All` pressed with a count, and the search box is enabled |
| 7 | Offline: `cd services/titration && PRE dotnet test Titration.Tests -nologo --filter "FullyQualifiedName~RequirementsChecker" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -3` | One `Passed!` line with `Total:` 20 or more; no `Failed!`, no `No test matches` |
| 8 | Offline: `PRE pnpm --filter @titration/web exec vitest run src/shell/PlaybooksPage.test.tsx --reporter=verbose` | Exit code 0, no failed test; among the passed tests one says the page shows the list it last had while it reads again |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
