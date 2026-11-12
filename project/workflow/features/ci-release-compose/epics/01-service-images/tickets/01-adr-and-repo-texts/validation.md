# Validation 01 · ADR 0023 and the repo texts about CI

Feature: `ci-release-compose` · Epic: `01-service-images` · Ticket: `01-adr-and-repo-texts`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. No server is needed.

```sh
git status --short
```

Ready when: the command prints a list of changed files (it may include files of other tickets of this feature) and no error.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `test -f docs/decisions/0023-ci-release-and-compose-stack.md && echo ok` | prints `ok` |
| 2 | `grep -c -E "^## (Context|Decision|Consequences)" docs/decisions/0023-ci-release-and-compose-stack.md` | prints `3` or more |
| 3 | `grep -c "2026-10-28" docs/decisions/0023-ci-release-and-compose-stack.md` | prints `1` or more |
| 4 | `for w in "infra/compose/" "ci.yml" "release.yml" "titration/<service>:<version>" "0006" "0022" "registry" "Dependabot"; do grep -q -F "$w" docs/decisions/0023-ci-release-and-compose-stack.md && echo "found $w" \|\| echo "MISSING $w"; done` | eight lines starting with `found`, none with `MISSING` |
| 5 | `grep -c "0023" docs/decisions/README.md` | prints `1` or more |
| 6 | `grep -rn "CI arrives later\|CI are not set yet\|CI come next\|There is no CI yet" AGENTS.md README.md .agents/skills/pre-push/SKILL.md; echo "exit $?"` | prints only `exit 1` (no matching line) |
| 7 | `grep -n "\.github/" AGENTS.md README.md` | at least one line per file, and each line mentions `workflow` |
| 8 | `git status --short \| grep -E "^\?\? [^/]+$"; echo "exit $?"` | prints only `exit 1` (no new file in the root) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
