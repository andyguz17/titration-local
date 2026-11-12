# Validation 05 · Fix a failed block on request

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Ticket: `05-fix-a-failed-block`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same commands as `03-block-authoring-skills-and-agent/validation.md` (the full stack). Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`; `ANTHROPIC_API_KEY` inherited by the Assistant's terminal.

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`; `curl -s http://localhost:3010/health` answers 200 with `"mcp":"available"`; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.
- Requests are typed in the Conversation of the dock opened with `Ask` on http://localhost:5184/analyses/pending-by-weekday/editor, then Enter; when a box with `Reject` and `Accept` appears, click `Accept`; wait until `Send` is back (up to 180 s).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test` | Both exit 0 |
| 2 | `grep -c -i "fix" services/assistant/.agent/agents/assistant.md services/assistant/.agent/skills/page-analysis-editor/SKILL.md services/assistant/.agent/agents/block-author.md` | 1 or more for each file |
| 3 | In the Editor, click block 1; in its code editor replace the code with `select * from no_such_view`; click `Run block`; wait until the row is red | The row of block 1 shows an error state with a reason |
| 4 | Request: `Why did block 1 fail?`; take a snapshot | The answer says the view or table does not exist (contains `no_such_view` or `does not exist` or `not found`), has no line starting with `Traceback` or `   at `, and offers to fix it (contains `fix`); no `Reject`/`Accept` box |
| 5 | Request: `Fix it.`; Accept; take snapshots every 3 s until done | Block 1 shows `Unsaved changes` and then a result; the row is no longer in the error state; lines `Wrote block 1 · unsaved` and `Ran block 1 · ok` |
| 6 | `curl -s http://localhost:3010/conversations $H`; newest id `X`; `curl -s http://localhost:3010/conversations/$X $H` | The last turn's steps include, in order, `confirm_plan`, `delegate_block-author`, `set_block_code`, `run_block`; exactly one `run_block` step |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the four dev servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
