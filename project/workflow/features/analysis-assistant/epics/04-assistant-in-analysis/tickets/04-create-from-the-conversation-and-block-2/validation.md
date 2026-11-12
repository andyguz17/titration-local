# Validation 04 · Create from the Conversation and offer block 2

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Ticket: `04-create-from-the-conversation-and-block-2`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same commands as `03-block-authoring-skills-and-agent/validation.md` (the full stack: both databases, HFS with the sample loaded, the runtime image, titration on 5162, mcp on 5160, assistant on 3010 with the MCP URL, web on 5184 with the Assistant enabled). Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`; `ANTHROPIC_API_KEY` inherited by the Assistant's terminal.

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`; `curl -s http://localhost:3010/health` answers 200 with `"mcp":"available"`; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `T` means `http://localhost:5162/analyses`.
- `F` is the name of the first folder in `curl -s $H $T/folders`.
- Requests are typed in the Conversation of the dock (Control+j, New conversation), then Enter; when a box with `Reject` and `Accept` appears, click `Accept`; wait until `Send` is back (up to 180 s).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test` | Both exit 0 |
| 2 | Open http://localhost:5184/; request: `Create an analysis called Weekly pending rate in the folder <F> from the TPAD template and open it.`; Accept; take a snapshot; read the URL | The URL is `/analyses/<id>/editor` of a new analysis; the head reads `Weekly pending rate`; lines `Created Weekly pending rate in <F>` with an `Open` link and `Opened Weekly pending rate · Editor`; the answer lists at least two of `service line`, `week`, `most often pending` |
| 3 | `curl -s $H "$T?folder=<id of F>"` | Lists `Weekly pending rate` |
| 4 | Request: `by week`; Accept; take a snapshot | One more block row than the template gave (the TPAD template creates 8, so the new one is block 9) with `Unsaved changes`; lines `Added block <n> · ` and `Wrote block <n> · unsaved` with the same `<n>` |
| 5 | `curl -s http://localhost:3010/conversations $H`; newest id `X`; `curl -s http://localhost:3010/conversations/$X $H` | The step names of the first turn include `confirm_plan`, `titration_create_analysis_from_template`, `navigate` in that order; the second turn includes `delegate_block-author` and `set_block_code` |
| 6 | Navigate to http://localhost:5184/analyses; new Conversation; request: `Create an analysis called Test two.` | The answer asks which folder (contains `folder`) and no `Reject`/`Accept` box appears |
| 7 | Request: `the first one`; Accept | Box appeared and, after Accept, the browser is on a new Editor whose head reads `Test two` |
| 8 | Navigate to http://localhost:5184/analyses; new Conversation; request: `How many rows are in the first view? Use hfs_run_sql.` | The answer gives a number and ends with `Start an analysis from it?` |
| 9 | Request: `yes, in the first folder` (the Assistant asks for a folder when none is named, as step 6 checks); Accept; take a snapshot | The browser is on a new Editor; block 1's code (in the detail) contains `select` (any case) |
| 10 | Request: `Rename it to Pending weekly.` | The answer says renaming is not available (contains `not`); the head still reads the previous name |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the four dev servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
