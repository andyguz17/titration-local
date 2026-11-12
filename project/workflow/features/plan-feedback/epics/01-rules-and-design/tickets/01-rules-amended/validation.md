# Validation 01 · Rules amended

Feature: `plan-feedback` · Epic: `01-rules-and-design` · Ticket: `01-rules-amended`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
cd /home/andres/Helios/titration/.claude/worktrees/plan-feedback
```

Ready when: `git branch --show-current` prints `feat/plan-feedback`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n "^10\. " AGENTS.md` | One line containing `proposal canvas`, `refine-canvas`, `Decision log` and `deferred`; it does not contain `add a pending row, do not improvise` |
| 2 | `grep -n "^4\. " AGENTS.md` | One line containing `current version` and `03-artifacts.md`; it does not contain `one page per version` |
| 3 | `grep -c "one page per version\|never deleted" .agents/skills/refine-canvas/SKILL.md AGENTS.md .agents/skills/ui/SKILL.md` | `0` for each file |
| 4 | `grep -n "delivery" .agents/skills/refine-canvas/SKILL.md` | At least one line |
| 5 | `git log --oneline origin/main..HEAD -- AGENTS.md` | One commit whose subject starts with `docs(agents):` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
