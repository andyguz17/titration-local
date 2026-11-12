# Validation 07 · Tool-call logs

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Ticket: `07-tool-call-logs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same commands as `03-block-authoring-skills-and-agent/validation.md` (the full stack). Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`; `ANTHROPIC_API_KEY` inherited by the Assistant's terminal. Start the assistant with its output redirected: append `> /tmp/assistant.log 2>&1` to its command (PowerShell: `*> C:\Temp\assistant.log`), and the mcp with `> /tmp/mcp.log 2>&1`.

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`; `curl -s http://localhost:3010/health` answers 200 with `"mcp":"available"`; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160, 3010 and 5184 free. Browser 1440 × 900.
- Requests are typed in the Conversation of the dock opened with `Ask` on http://localhost:5184/analyses/pending-by-weekday/editor, then Enter; wait until `Send` is back (up to 180 s).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; a passing test with a title containing `MARKER` or `never logs` |
| 2 | Request: `Call read_analysis, then read 3 sample rows of the first view with titration_get_view_sample_rows, and tell me the column names.` | An answer with column names arrives |
| 3 | `grep "assistant.tool" /tmp/assistant.log \| tail -5` | One line with `"tool":"read_analysis"` and `"source":"client"`, one with `"tool":"titration_get_view_sample_rows"` and `"source":"mcp"`; both have `organization`, `user`, `conversation`, `turn`, `callId`, `agent`, `"analysis":"pending-by-weekday"`, `durationMs` and `"ok":true` |
| 4 | Take the `correlation` (or `turn` correlation field) of the mcp-sourced line; `grep "<that value>" /tmp/mcp.log` | A line with `"tool":"titration_get_view_sample_rows"` |
| 5 | Request: `Ask me for confirmation of this plan with confirm_plan: say hello.`; wait 12 s with the box on screen; click `Accept`; wait until `Send` is back | An answer arrives |
| 6 | `grep '"tool":"confirm_plan"' /tmp/assistant.log \| tail -1` (the `assistant.tool` event; a plain `confirm_plan` grep also matches the `assistant.model` event that lists tool names) | Has `"decision":"accept"` and `durationMs` of at least 10000; the line does not contain `say hello` |
| 7 | `grep -c -i "select \|traceback\|say hello" /tmp/assistant.log` | 0 |
| 8 | `grep -c -i "select " /tmp/mcp.log` | 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the four dev servers; delete /tmp/assistant.log and /tmp/mcp.log
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
