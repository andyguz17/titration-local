# Validation 03 · The block author tries before returning

Feature: `assistant-reliability` · Epic: `03-try-block` · Ticket: `03-block-author-tries-before-returning`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/assistant check
pnpm --filter @titration/assistant test
cd apphost && aspire run -- --Assistant:Enabled=true
```

Ready when: `GET http://localhost:3000/health`, `GET http://localhost:5162/health` and `GET http://localhost:5160/health` answer 200.

## Preconditions

- An analysis `A` with one query block that ran ok and returns two rows with distinct `k` (`a`, `b`) under `-- output: dup` (create with steps 1 and 2 of validation `01-chart-rules-in-run/02`, with `b` in place of the second `a`, then run it). Note `R`, the count of `GET /analyses/A/runs` items.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "titration_try_block" services/assistant/.agent/agents/block-author.md` | At least 2 (tools line and body) |
| 2 | `grep -c -i "cannot be run by you" services/assistant/.agent/agents/block-author.md` | `0` |
| 3 | `grep -c -i "try" services/assistant/.agent/skills/blocks/analysis-sql/SKILL.md` | At least 1 |
| 4 | `pnpm --filter @titration/assistant test 2>&1 \| grep -c -i "tried five times"` | At least 1 |
| 5 | In the browser open `http://localhost:5174/analyses/A`, click `Ask`, send `Add a bar chart of v by k from block 1`, click `Approve plan` when the Plan shows, wait up to 3 min | The Plan's chart step shows done with a line `Ran block 2 · chart drawn`; block 2 draws two bars |
| 6 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/A/runs` and count `items` | `R + 1` (the page run of block 2) or `R + 2` when the Plan also ran the analysis; never more |
| 7 | In the Aspire dashboard's logs of `assistant`, filter `assistant.tool` lines | At least one line with tool `titration_try_block` and agent `block-author` |
| 8 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run`. The analysis may stay; do not save a version.
