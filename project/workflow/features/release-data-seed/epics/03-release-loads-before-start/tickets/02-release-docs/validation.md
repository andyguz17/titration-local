# Validation 02 · The release documents describe the seed

Feature: `release-data-seed` · Epic: `03-release-loads-before-start` · Ticket: `02-release-docs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in Git Bash from the worktree `/home/andres/Helios/titration/.claude/worktrees/release-data-seed`. No server needed.

```sh
pwd
```

Ready when: the path printed ends in `release-data-seed`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n "^## Amendment" docs/decisions/0025-release-deploys-to-titration-heliossoftware.md \| wc -l` | Prints `2` |
| 2 | `awk '/^## Amendment/{n++} n==2' docs/decisions/0025-release-deploys-to-titration-heliossoftware.md > /tmp/adr25-second.md; for w in "3,045" 'bulk-submit' northgate-health 180 TITRATION_FRESH_DEPLOY 152 153; do grep -q -- "$w" /tmp/adr25-second.md \|\| echo "MISSING $w"; done; echo checked` | Prints only `checked` |
| 3 | `grep -c -i "sample" /tmp/adr25-second.md` | Prints `0` |
| 4 | `grep -n "^## Amendment" docs/decisions/0024-synthea-fixtures-committed-modules.md \| wc -l` and `grep -c "infra/compose/seed/load.sh" docs/decisions/0024-synthea-fixtures-committed-modules.md` | `1` and at least `1` |
| 5 | `tail -2 docs/decisions/README.md` | A line starting with a 2026 date that contains `0024`, `0025` and `release-data-seed` |
| 6 | `grep -n "seed: done" RELEASING.md .agents/skills/release/SKILL.md \| wc -l` | At least `2` |
| 7 | `grep -n -i "TPAD" RELEASING.md infra/README.md infra/compose/README.md \| wc -l` | At least `3` |
| 8 | `grep -n "TITRATION_FRESH_DEPLOY" infra/README.md \| grep -c -i "seed"` | At least `1` |
| 9 | `grep -c "infra/compose/seed/load.sh" packages/synthea-fixtures/README.md` | At least `1` |
| 10 | `grep -n -i -w "import\|sync\|imports\|syncs\|synced\|imported" RELEASING.md infra/README.md infra/compose/README.md .agents/skills/release/SKILL.md docs/decisions/0025-release-deploys-to-titration-heliossoftware.md docs/decisions/0024-synthea-fixtures-committed-modules.md \| grep -v "import-mode"; echo "rc=$?"` | No matching lines; prints `rc=1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -f /tmp/adr25-second.md
```
