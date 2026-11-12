# Validation 01 · Chart skill from the catalog

Feature: `analysis-chart-kinds` · Epic: `06-assistant-picks-the-kind` · Ticket: `01-chart-skill-from-catalog`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, Storybook http://localhost:6106.
```

Ready when: `GET http://localhost:5274` answers 200 and `curl -s http://localhost:3100/health` contains `"configured":true` and `"database":"available"`.

## Preconditions

- "Chart kinds sample" has a finished run with no failed block (create it as in `05-editor-draws-and-selects/01-editor-document-run`, Preconditions); A is the analysis id.
- The Assistant is on: `curl -s http://localhost:3100/health` contains `"configured":true` and `"database":"available"`. The key comes from the stack; never print it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In a shell in `/home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds`: `for k in area bar bar-line box-plot bubble control funnel heatmap histogram horizontal-bar line scatter stacked-area stacked-bar waterfall; do grep -c -- "$k" services/assistant/.agent/skills/blocks/analysis-chart/SKILL.md; done; wc -l < services/assistant/.agent/skills/blocks/analysis-chart/SKILL.md` | Fifteen numbers, each 1 or more; then a number below 150 |
| 2 | `grep -rli 'echarts' services/assistant/.agent/` | No output |
| 3 | `pnpm --filter @titration/assistant check; echo exit=$?` and `pnpm --filter @titration/assistant test; echo exit=$?` | Both end with `exit=0` |
| 4 | `cp packages/ui/schemas/chart-catalog.v1.json /tmp/cat.bak && sed -i '0,/"use": *"/s//"use": "X /' packages/ui/schemas/chart-catalog.v1.json && pnpm --filter @titration/assistant test; echo exit=$?; cp /tmp/cat.bak packages/ui/schemas/chart-catalog.v1.json` | `exit=` followed by a number that is not 0 |
| 5 | `curl -s http://localhost:5262/analyses/A -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` and count the blocks | A number; note it as N0 |
| 6 | Navigate to `http://localhost:5274/analyses/A/editor`; click `Ask` in the head; click `New conversation` if a Conversation is open; type in the box with placeholder `Start a new Conversation about this analysis`: `Add a chart of how stay length is distributed, using the table from the first block.` and press Enter | The message appears in the Conversation |
| 7 | Wait until a Plan card with the button `Approve plan` is shown or `Send` is back (up to 120 s). If the Plan card is shown, click `Approve plan`. Then wait until `Send` is back (up to 300 s) | `Send` is back; the Conversation's last answer mentions a histogram |
| 8 | `curl -s http://localhost:5262/analyses/A -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` | The number of blocks is N0 + 1 or more; one chart block that was not there before has code containing `histogram` as its kind; the block before it is a `compute` or `sql` block that was not there before, or the chart's `data.datasetId` names a dataset of an existing block with bin columns |
| 9 | In the Editor, scroll to the new chart block; `browser_evaluate` `() => document.body.innerText.includes('Chart spec is not valid') || document.body.innerText.includes('Chart data cannot be drawn') || document.body.innerText.includes('could not be drawn')` | `false`; the new chart block shows a drawn chart (an `svg` wider than 300 px inside it) |
| 10 | `curl -s http://localhost:5262/analyses/A/runs -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` and, for the runs started after step 6, count block entries with `status` `failed` whose `reason` starts with `Chart` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/cat.bak   # the blocks the Assistant added stay; they do not affect other tickets
```
