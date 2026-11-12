# Validation 02 · Inline question

Feature: `analysis-plans` · Epic: `04-plan-in-the-page` · Ticket: `02-inline-question`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same as validation 01 of this epic (titration with samples on 5162, mcp on 5160, assistant on 3010 with `ASSISTANT_MCP_URL`, web on 5184 with `VITE_ASSISTANT_ENABLED=true`), run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`. `ANTHROPIC_API_KEY` inherited by the Assistant's terminal.

Ready when: `curl -s http://localhost:3010/health` has `"mcp":"available"`, `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160, 3010 and 5184 free. Browser 1440 × 900.
- Open http://localhost:5184/analyses/pending-by-weekday/editor; note the id of the second block from `curl -s http://localhost:5162/analyses/pending-by-weekday -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"` (`blocks[1].id`) as `B2`.
- Requests are typed in a Conversation opened with `Ask` in the head, then Enter. "Wait" means until the composer shows `Send` (up to 180 s).
- `PLAN` is the text `Propose a plan with confirm_plan with three steps of kind other: step 1 say A; step 2 use ask_person to ask "Keep observation discharges?" with options "Keep them in" and "Leave them out" and blockId <B2>; step 3 say the choice. After I approve, do them calling plan_step for each.` with `<B2>` replaced.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test` | Both exit 0; passing tests whose names contain `question` and `Question in the Conversation` |
| 2 | Type `PLAN`; click `Approve plan` when the card appears; wait up to 90 s for the question | Under step 2 the card shows `Keep observation discharges?` with buttons `Keep them in` and `Leave them out`; the composer placeholder reads `Waiting for your answer` |
| 3 | Look at the Editor | The second block's row shows `Question in the Conversation`; the second block is selected; its detail shows the band `The Assistant is asking about this block. Answer in the Conversation.` |
| 4 | Click `Keep them in`; wait | The card shows `Answered: Keep them in` in place of the buttons; the footer ends `3 of 3 done`; the row meta and the band are gone |
| 5 | Type `PLAN` again; click `Approve plan`; wait for the question; type `Leave them out` in the composer and press Enter; wait | The card shows `Answered: Leave them out`; footer `3 of 3 done`; no new person message `Leave them out` appears as a separate turn |
| 6 | Type `Use ask_person to ask me "Tea or coffee?" with options Tea and Coffee, then repeat my choice.`; wait for the question | A question card with buttons `Tea` and `Coffee`, outside any plan; no block row says `Question in the Conversation` |
| 7 | Click `Tea`; wait | `Answered: Tea`; the answer contains `Tea` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the four servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
