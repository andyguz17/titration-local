# Validation 01 · Skill template and index

Feature: `analysis-one-shot` · Epic: `01-knowledge-library` · Ticket: `01-skill-template-and-index`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`.

```sh
pnpm --filter @titration/assistant check
pnpm --filter @titration/assistant test
```

Ready when: both commands exit 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "^## " services/assistant/.agent/skills/TEMPLATE.md` | At least 6 |
| 2 | `grep -n "^## Use when\|^## Know\|^## Do\|^## Usually matters\|^## Avoid\|^## Check\|^## Pitfalls" services/assistant/.agent/skills/TEMPLATE.md` | All seven headings present; `Use when` has the lowest line number and `Pitfalls` the highest |
| 3 | `grep -n "^name:\|^description:\|^kind:" services/assistant/.agent/skills/TEMPLATE.md` | Three lines, one per field |
| 4 | `grep -c -i "never prescribe\|informs" services/assistant/.agent/skills/TEMPLATE.md` | At least 1 |
| 5 | For each of `analysis-chart analysis-commentary analysis-compute analysis-sql tool-choice titration-overview page-home page-analyses page-analysis-editor page-analysis-data page-analysis-document page-analysis-runs page-analysis-history page-analysis-publish`: `grep -c "<name>" services/assistant/.agent/README.md` | Each at least 1 |
| 6 | `grep -c "assistant\|block-author\|document-reader\|page-explainer" services/assistant/.agent/README.md` | At least 4 |
| 7 | `grep -c "\.agent/README.md" services/assistant/README.md` | At least 1 |
| 8 | Create the folder `services/assistant/.agent/skills/zz-probe` with a one-line `SKILL.md`, run `pnpm --filter @titration/assistant test`, then delete the folder | The test run fails and its output contains `zz-probe` |
| 9 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -rf services/assistant/.agent/skills/zz-probe
```
