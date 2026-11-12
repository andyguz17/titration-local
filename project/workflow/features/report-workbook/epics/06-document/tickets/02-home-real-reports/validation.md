# Validation 02 · Home shows real reports, not fixed rows

Feature: `report-workbook` · Epic: `06-document` · Ticket: `02-home-real-reports`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/health` prints `200`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5562`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine: another validator started it) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RW 0602 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`.
- HOME is the list of Home endpoints: the paths under `/home` in `services/titration/openapi/titration.json` of the worktree (`grep -o '"/home[^"]*"' services/titration/openapi/titration.json`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | For each path in HOME: `curl -s H T<path> \| grep -c "Q3 2026 Executive Briefing"` | `0` for every path |
| 2 | For each path in HOME: `curl -s H T<path> \| grep -c "RID"` | `1` or more for at least one path (the recent items) |
| 3 | Open `http://localhost:5574/` in the browser and search the page text for `Q3 2026 Executive Briefing` | It does not appear |
| 4 | On the same page, press the row that shows TITLE | The address becomes `/reports/RID/editor` |
| 5 | `pnpm --filter @titration/web exec vitest run src/pages/home 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed`, no `failed` |
| 6 | `cd services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test --filter "FullyQualifiedName~Home" 2>&1 \| grep -E 'Passed!\|Failed!' \| tail -3` | `Passed!`, no `Failed!` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
