# Validation 01 · Grounded block author

Feature: `analysis-one-shot` · Epic: `03-blocks-that-run` · Ticket: `01-grounded-block-author`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/assistant check
pnpm --filter @titration/assistant test
cd apphost && aspire run -- --Assistant:Enabled=true --Titration:SeedSamples=true
```

Ready when: `GET http://localhost:3000/health` answers 200 and `GET http://localhost:5162/health` answers 200.

## Preconditions

- `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/folders` lists a folder "Pending at discharge"; note the id `<A>` of the analysis "Tests Pending at Discharge" from `GET /analyses?folder=<that folder id>`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c -i "never invent\|does not exist\|exists" services/assistant/.agent/agents/block-author.md` | At least 2 |
| 2 | `grep -c -i "expected shape\|Returns about" services/assistant/.agent/agents/block-author.md` | At least 1 |
| 3 | `grep -c -i "existing output\|an output that exists\|earlier block" services/assistant/.agent/skills/blocks/analysis-chart/SKILL.md` | At least 1 |
| 4 | `grep -c -i "empty\|too many rows\|aggregate" services/assistant/.agent/skills/blocks/analysis-sql/SKILL.md` | At least 2 |
| 5 | `curl -N -s -X POST http://localhost:3000/conversations/val-ba-1/turns -H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "X-User-Role: editor" -d '{"text":"Add a chart of pending tests per week","context":{"page":{"path":"/analyses/<A>","label":"Tests Pending at Discharge","kind":"analysis-editor"},"item":{"id":"<A>","kind":"analysis","label":"Tests Pending at Discharge"}}}'` and wait for `paused` | The stream contains a `confirm` event with a plan |
| 6 | `curl -N -s -X POST http://localhost:3000/conversations/val-ba-1/turns -H "Content-Type: application/json" -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "X-User-Role: editor" -d '{"text":"yes","context":{"page":{"path":"/analyses/<A>","label":"Tests Pending at Discharge","kind":"analysis-editor"},"item":{"id":"<A>","kind":"analysis","label":"Tests Pending at Discharge"}}}'` and wait for the stream to end | Events include `tool.started` with `"name":"delegate_block-author"` and, with `"agent":"block-author"`, a `tool.started` for `hfs_run_sql` or `read_analysis`; the stream ends with `done` or `paused` (client tool), not `error` |
| 7 | `curl -s http://localhost:3000/conversations/val-ba-1 -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` and read the last turn's `answer` | It does not contain the words "invented", "assumed" or "hypothetical"; it names the output or view the chart reads |
| 8 | Repeat steps 5 and 6 on conversation `val-ba-2` with the text "Show the cost in dollars of each pending test" | The answer or the question says the data has no cost (or price) and names an alternative (volume, category, send-out); no block code in the answer references a cost column |
| 9 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run`. The Conversations `val-ba-1` and `val-ba-2` may stay.
