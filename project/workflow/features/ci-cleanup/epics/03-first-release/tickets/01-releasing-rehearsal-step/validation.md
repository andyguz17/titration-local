# Validation 01 · RELEASING.md rehearsal step

Feature: `ci-cleanup` · Epic: `03-first-release` · Ticket: `01-releasing-rehearsal-step`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-cleanup`. The ticket is committed on `feat/ci-cleanup`.

```sh
git branch --show-current
git status --short
```

Ready when: the branch is `feat/ci-cleanup` and the tree is clean.

## Preconditions

- `gh auth status` succeeds.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "workflow ci.yml" RELEASING.md .agents/skills/release/SKILL.md` | `0` and `0` |
| 2 | `grep -nE "^#+ .*(Prepare|Rehearse|Create a Release)" RELEASING.md` | three headings in this order: Prepare, Rehearse, Create a Release |
| 3 | `grep -c "v0.0.0-rehearsal\." RELEASING.md` | `1` or more |
| 4 | `grep -c "cleanup-tag" RELEASING.md` | `2` or more (rehearsal delete and failure recovery) |
| 5 | `grep -c "infra/compose/README.md#install-from-a-github-release" RELEASING.md` | `1` or more |
| 6 | `grep -cE "Web.*Services.*Packages.*Images.*Infra" RELEASING.md .agents/skills/release/SKILL.md` | `1` or more in each file |
| 7 | `grep -oE "\]\([^)#]+" RELEASING.md \| sed 's/](//' \| grep -v "^http" \| sort -u \| while read -r p; do [ -e "$p" ] \|\| echo "missing $p"; done` | nothing printed |
| 8 | Copy the precondition command from `RELEASING.md` step 1 exactly, replace `<sha>` with `$(git rev-parse origin/main)` if the doc says so, run it | exit 0 and one or more lines of `<run name> <conclusion>` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing.
