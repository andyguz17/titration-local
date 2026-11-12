# Validation 06 · Confirmed actions: save, restore, publish, deprecate

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Ticket: `06-confirmed-actions-versions-and-publish`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same commands as `03-block-authoring-skills-and-agent/validation.md` (the full stack). Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`; `ANTHROPIC_API_KEY` inherited by the Assistant's terminal.

Ready when: `curl -s http://localhost:5162/health` answers 200 with `"hfs":"ready"`; `curl -s http://localhost:3010/health` answers 200 with `"mcp":"available"`; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`; `T` means `http://localhost:5162/analyses`.
- `N`: create a fresh analysis with `curl -s -X POST $H -H "Idempotency-Key: v6" -d '{"template":"tpad","title":"Validation six","periodStart":"2026-07-01","periodEnd":"2026-09-30","serviceLine":"all"}' $T/from-template`; note its id as `N`. Run it once from the page (`Run` in the head) and wait until it finishes, so publish checks that need a run pass.
- Requests are typed in the Conversation of the dock opened with `Ask` on http://localhost:5184/analyses/$N/editor, then Enter; when a box with `Reject` and `Accept` appears, click `Accept`; wait until `Send` is back (up to 180 s).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test`, `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test` | All exit 0 |
| 2 | Click block 1; append `-- edited` to its code in the code editor; confirm the head shows `Unsaved changes`. Request: `Save a version with the message Weekly rate.`; Accept; take a snapshot | The head shows a version number and no `Unsaved changes`; a line `Saved version 0.1 · Weekly rate` |
| 3 | `curl -s $H $T/$N/versions` | `"latest":"0.1"` with message `Weekly rate` |
| 4 | Request: `Publish it.`; if the answer lists failing checks instead of a box, make them pass as the answer says (for example run the analysis) and repeat; Accept; take a snapshot | The head shows the Published badge; a line `Published 1.0`; `GET /conversations/<newest>` has steps `titration_get_publish_checks` then `titration_publish_version` |
| 5 | Request: `What changed in the last version?` | The answer names the version it read and its block changes (1.0 was published straight from 0.1, so it may say that 1.0 changed no block and that 0.1 added the template's blocks); `GET /conversations/<newest>` last turn has a step `titration_get_version` with `"outcome":"ok"` and no `confirm_plan` |
| 6 | Click block 1; append `-- again` to its code; request: `Save a version with the message Again.`; Accept | A line `Saved version 1.1 · Again` |
| 7 | Request: `Restore the previous version.`; take a snapshot of the box before accepting; Accept; open the History segment; take a snapshot | The box's sentence contains `1.0`; a line starting with `Restored version 1.0 as `; History lists the new version at the top |
| 8 | Request: `Deprecate it.`; take a snapshot of the box; Accept; take a snapshot | The box's sentence contains `read-only`; the Deprecated banner is shown in the page; a line `Deprecated Validation six` |
| 9 | Request: `Call set_block_code on block 1 with the code select 2 as n.` | A failed step line `This analysis is read-only` |
| 10 | Open http://localhost:5184/analyses/pending-by-weekday/editor; `Ask`; request: `Add a SQL block at the end that counts rows per weekday, and save a version with the message Weekday counts.`; take a snapshot of the box; Accept | One box whose sentence mentions both the block and the save; after it, lines `Added block `, `Wrote block `, and `Saved version <n> · Weekday counts`; exactly one `confirm_plan` step in that turn |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the four dev servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
