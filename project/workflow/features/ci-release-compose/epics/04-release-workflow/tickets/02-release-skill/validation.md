# Validation 02 · The release skill

Feature: `ci-release-compose` · Epic: `04-release-workflow` · Ticket: `02-release-skill`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. No server is needed.

```sh
test -f .agents/skills/release/SKILL.md && echo present
```

Ready when: it prints `present`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `head -5 .agents/skills/release/SKILL.md` | the first line is `---`, and the lines include `name: release` and `description:` |
| 2 | `wc -l < .agents/skills/release/SKILL.md` | a number under `150` |
| 3 | `for w in "git tag -a" "git push origin" "gh run watch" "gh release view" "gh release delete" "-rc." "infra/compose/README.md" "0023"; do grep -q -F -- "$w" .agents/skills/release/SKILL.md && echo "found $w" \|\| echo "MISSING $w"; done` | eight `found` lines |
| 4 | `grep -c -E "^\|.*release" .agents/skills/README.md; grep -c -E "^\|.*\`release\`" AGENTS.md` | both `1` or more |
| 5 | `grep -c -E "force|--force|push origin main|push -f" .agents/skills/release/SKILL.md` | `0` |
| 6 | `grep -c -i "see the workflow" .agents/skills/release/SKILL.md` | `0` |
| 7 | `git status --short \| grep -E "^\?\? [^/]+$"; echo "exit $?"` | prints only `exit 1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
