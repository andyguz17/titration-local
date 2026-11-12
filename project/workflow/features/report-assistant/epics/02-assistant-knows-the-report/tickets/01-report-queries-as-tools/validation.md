# Validation 01 · The Report queries as read-only tools

Feature: `report-assistant` · Epic: `02-assistant-knows-the-report` · Ticket: `01-report-queries-as-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100. Repository commands run in /home/andres/Helios/titration/.claude/worktrees/report-assistant.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5262/health` prints `200` and `curl -s http://localhost:3100/health` answers 200 with `"configured":true`.

## Preconditions

- `H` means `-H "X-Organization-Id: northgate-health" -H "Content-Type: application/json"`; `T` means `http://localhost:5262`; `S` means `http://localhost:3100`; `U` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `A` means `tests-pending-at-discharge`, a published analysis of the stack. Type them literally in every command.
- A finished run exists and its id is RUN: read `curl -s H T/reports/sources/analyses/A/runs`; if `runs` is empty, send `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{}' T/analyses/A/runs` once (an answer 409 `run_in_progress` is fine) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A report of your own exists; its title is TITLE = `RA 0201 ` followed by the output of `date +%s`, and its id is RID: `curl -s -X POST H -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"TITLE"}' T/reports` answers 201 with `id`. SID is the `id` of the section titled "One-page summary" in `curl -s H T/reports/RID`.
- NUM is the first entry of `numbers` in `curl -s H T/reports/sources/analyses/A/runs/RUN/outputs` (its `ref`, `title` and `value`); TAB is the first entry of `tables` (its `ref` and `title`).
- Browser steps run in a browser you drive yourself; other validators run at the same time with their own reports. A report's text is never saved in this feature: do not reload the page unless a step says so.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s S/capabilities \| grep -o '"name":"titration_[a-z_]*report[a-z_]*"' \| sort -u` | Exactly these three: `titration_get_report`, `titration_list_report_run_outputs`, `titration_list_reports` |
| 2 | `curl -s S/capabilities \| python3 -c "import sys,json; print(sorted((t['name'],t['readOnly']) for t in json.load(sys.stdin)['tools'] if 'report' in t['name']))"` | Three pairs, every one with `True` |
| 3 | `curl -s S/capabilities \| grep -c -E 'get_output\|validate_report\|propose_sections\|propose_binding'` | `0` |
| 4 | `cd services/mcp && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test Titration.Mcp.Tests -nologo --filter "FullyQualifiedName~Report" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -3` | One `Passed!` line, no `Failed!`, no `No test matches` |
| 5 | `grep -c -E "titration_list_reports\|titration_get_report\|titration_list_report_run_outputs" services/mcp/README.md` | `3` or more |
| 6 | Open `http://localhost:5274/reports/RID/editor`, press Ask and send: `What is the exact title of this report? Read it with your tools and answer with the title only.` | Within 3 minutes the answer contains TITLE |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
