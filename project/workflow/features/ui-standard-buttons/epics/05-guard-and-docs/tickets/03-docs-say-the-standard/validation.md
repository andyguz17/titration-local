# Validation 03 · The documents say the standard

Feature: `ui-standard-buttons` · Epic: `05-guard-and-docs` · Ticket: `03-docs-say-the-standard`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

No server is needed. Run in `/home/andres/Helios/titration/.claude/worktrees/ui-standard-buttons`.

Ready when: `ls .agents/skills/ui/SKILL.md` prints the path.

## Preconditions

- None. Every step only reads documents.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n "Button" .agents/skills/ui/SKILL.md \| head -20` and read the Button row of the component table | The row names the text sizes 30, 28 and 26 and the icon sizes 32, 28 and 24, and no size of 34 |
| 2 | `grep -n "^\| 312 \|" docs/design/05-pending.md` and read the row | The row says the button part of the standard is in the design system files and in `packages/ui`, with a date of December 2026 or later |
| 3 | `grep -c -E "^\| 33[456] \|" docs/design/05-pending.md` | `3` |
| 4 | `grep -rn -i -E "radius-button[^0-9]{0,12}9\b\|9 ?px (radius\|corner)" docs/design/01-design-system.md docs/design/mockups/design-system/README.md docs/design/mockups/design-system/components/Button/README.md docs/design/mockups/design-system/components/IconButton/README.md packages/ui/README.md .agents/skills/ui/SKILL.md \| wc -l` | `0` |
| 5 | Read the section of `docs/modules/00-shell/ui-standard-buttons/brief.md` that lists what `packages/ui` has | It does not say the corner of a button is 9 px nor that the variants carry a shadow |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
