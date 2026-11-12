# Validation 03 · Block skills neutral

Feature: `assistant-reliability` · Epic: `05-skills-as-guidance` · Ticket: `03-block-skills-neutral`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`.

```sh
pnpm --filter @titration/assistant check
```

Ready when: the command exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -r -i -l "v_pending\|pending_at_discharge\|encounters\|lab_orders\|lab_results\|test_catalog\|TPAD\|pending rate" services/assistant/.agent \| wc -l` | `0` |
| 2 | `grep -c -i "unique" services/assistant/.agent/skills/blocks/analysis-sql/SKILL.md` | At least 1 |
| 3 | `grep -c -i "hfs_run_sql" services/assistant/.agent/skills/blocks/analysis-sql/SKILL.md` | At least 1 |
| 4 | `grep -c -i "titration_try_block\|try" services/assistant/.agent/skills/blocks/analysis-sql/SKILL.md` | At least 1 |
| 5 | `grep -c "Chart data cannot be drawn" services/assistant/.agent/skills/blocks/analysis-chart/SKILL.md` | At least 1 |
| 6 | `grep -c -i "unique\|repeat" services/assistant/.agent/skills/blocks/analysis-chart/SKILL.md` | At least 1 |
| 7 | `for f in services/assistant/.agent/skills/blocks/*/SKILL.md services/assistant/.agent/skills/pages/page-home/SKILL.md services/assistant/.agent/skills/product/titration-overview/SKILL.md; do wc -l < "$f"; done` | Every number below 150 |
| 8 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
