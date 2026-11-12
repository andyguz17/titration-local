# Validation 02 · Skills in four folders

Feature: `analysis-one-shot` · Epic: `01-knowledge-library` · Ticket: `02-skills-in-four-folders`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`.

```sh
pnpm --filter @titration/assistant check
pnpm --filter @titration/assistant test
pnpm --filter @titration/assistant test:e2e
```

Ready when: the three commands exit 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls services/assistant/.agent/skills/` | Exactly: `TEMPLATE.md`, `analysis-types`, `blocks`, `pages`, `product` |
| 2 | `ls services/assistant/.agent/skills/pages/` | Exactly the eight: `page-analyses page-analysis-data page-analysis-document page-analysis-editor page-analysis-history page-analysis-publish page-analysis-runs page-home` |
| 3 | `ls services/assistant/.agent/skills/blocks/` | Exactly: `analysis-chart analysis-commentary analysis-compute analysis-sql` |
| 4 | `ls services/assistant/.agent/skills/product/` | Exactly: `titration-overview tool-choice` |
| 5 | `ls services/assistant/.agent/skills/analysis-types/` | `README.md` plus, since ticket 04/01, `tests-pending-at-discharge/`; nothing else |
| 6 | `find services/assistant/.agent/skills -name SKILL.md \| wc -l` | 15 (14 moved skills plus the analysis-type skill from ticket 04/01) |
| 7 | `mkdir -p services/assistant/.agent/skills/zz-stray && printf -- "---\nname: zz-stray\ndescription: probe\nkind: product\n---\n## Use when\nx\n" > services/assistant/.agent/skills/zz-stray/SKILL.md && pnpm --filter @titration/assistant test; rm -rf services/assistant/.agent/skills/zz-stray` | The test run fails and its output contains `zz-stray` |
| 8 | `pnpm --filter @titration/assistant test` | Exit 0 |
| 9 | `grep -c "pages/\|blocks/\|product/\|analysis-types/" services/assistant/README.md` | At least 1 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -rf services/assistant/.agent/skills/zz-stray
```
