# Validation 03 · Skills rewritten to the template

Feature: `analysis-one-shot` · Epic: `01-knowledge-library` · Ticket: `03-skills-rewritten-to-the-template`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`.

```sh
pnpm --filter @titration/assistant check
pnpm --filter @titration/assistant test
```

Ready when: both exit 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `for f in $(find services/assistant/.agent/skills/pages services/assistant/.agent/skills/blocks services/assistant/.agent/skills/product -name SKILL.md); do printf "%s " "$f"; grep -c "^## Use when$\|^## Know$\|^## Do$\|^## Avoid$\|^## Check$" "$f"; done` | 14 lines, each ending in `5` (analysis-type skills use `## Usually matters` instead of `## Do`, so they are left out here) |
| 2 | `for f in $(find services/assistant/.agent/skills -name SKILL.md); do grep -n "^## " "$f" \| head -1; done` | Every first heading is `## Use when` |
| 3 | `for f in $(find services/assistant/.agent/skills -name SKILL.md); do wc -l < "$f"; done \| sort -n \| tail -1` | A number below 150 |
| 4 | `grep -L "^kind: " $(find services/assistant/.agent/skills -name SKILL.md)` | No output |
| 5 | `grep -l "^kind: page" $(find services/assistant/.agent/skills -name SKILL.md) \| grep -vc "/pages/"` | 0 |
| 6 | `grep -l "^kind: block" $(find services/assistant/.agent/skills -name SKILL.md) \| grep -vc "/blocks/"` | 0 |
| 7 | `grep -rci "chat" $(find services/assistant/.agent/skills -name SKILL.md) \| grep -v ":0"` | No output |
| 8 | Copy `services/assistant/.agent/skills/product/tool-choice/SKILL.md` to a backup, delete the line `## Check` from it, run `pnpm --filter @titration/assistant test`, restore the backup | The test run fails and the output contains `tool-choice` |
| 9 | `pnpm --filter @titration/assistant test` | Exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Restore `tool-choice/SKILL.md` from the backup if step 8 left it changed.
