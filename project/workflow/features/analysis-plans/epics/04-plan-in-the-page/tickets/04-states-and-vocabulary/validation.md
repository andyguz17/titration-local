# Validation 04 · States and vocabulary

Feature: `analysis-plans` · Epic: `04-plan-in-the-page` · Ticket: `04-states-and-vocabulary`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Same as validation 01 of this epic (titration with samples on 5162, mcp on 5160, assistant on 3010 with `ASSISTANT_MCP_URL`, web on 5184 with `VITE_ASSISTANT_ENABLED=true`), run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`. `ANTHROPIC_API_KEY` inherited by the Assistant's terminal.

Ready when: `curl -s http://localhost:3010/health` has `"mcp":"available"`, `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160, 3010 and 5184 free. Browser 1440 × 900.
- Requests are typed in a Conversation opened with `Ask` in the head on http://localhost:5184/analyses/pending-by-weekday/editor, then Enter.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm check` then `pnpm test` at the root | Both exit 0 |
| 2 | `grep -rniE "\bchat\b|delegated task|\bpause\b|edit plan" apps/web/src packages/ui/src services/assistant/.agent --include=*.ts --include=*.tsx --include=*.md -l` | No file, or only test files whose names end in `.test.ts` or `.test.tsx` |
| 3 | `grep -rn "Describe it to the assistant" apps/web/src` | No line |
| 4 | Type `Propose a plan with confirm_plan with two steps of kind other: step 1 say A; step 2 call delegate_page_explainer to explain the Editor page in 600 words. After I approve do both with plan_step.`; click `Approve plan`; when step 2 shows as running, kill the assistant process | Within 10 s the card reads `Stopped after step 1 of 2 · connection lost` with a `Continue` button that is disabled; the Shell shows its reconnecting notice |
| 5 | Open http://localhost:5184/analyses/new in a second tab | `Describe it to the Assistant` is absent from the list |
| 6 | Start the assistant again with the same command; wait for `curl -s http://localhost:3010/health` to answer 200; look at both tabs without reloading | In the first tab `Continue` is enabled and the reconnecting notice is gone; in the second tab `Describe it to the Assistant` is present |
| 7 | Click `Continue`; wait until `Send` is back | The new card ends `2 of 2 done` |
| 8 | `grep -n "plan_step\|ask_person\|continue\|document-reader\|ASSISTANT_TITRATION_URL" services/assistant/README.md`; `grep -n "documents\|PUT /analyses/{id}" services/titration/README.md`; `grep -n "titration_create_analysis\|titration_update_analysis\|titration_get_document" services/mcp/README.md`; `grep -n "Describe it" apps/web/README.md`; `grep -n "Attach\|Plan" packages/ui/README.md`; `grep -n "Documents__Path" apphost/README.md` | Each grep returns at least one line |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the four servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
```
