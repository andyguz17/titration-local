# Validation 03 · ui skill: consumer setup and composition

Feature: `shell-frame` · Epic: `06-decisions-and-rules` · Ticket: `03-ui-skill-consumer`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
# nothing to start
```

Ready when: the repository is checked out.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n "^## " .agents/skills/ui/SKILL.md` | Lines for: Where the design lives, Rules fixed by the design, Procedure for a UI change, Component library, Consumer setup, Composition, Checks (order of the two new ones: Consumer setup before Composition, both before Checks) |
| 2 | `for w in "workspace:\*" "@helios/ui/styles.css" "theme.css" "helios.css" "copied" "Figtree" "IBM Plex Mono" "checkTheme" "shell-shell-dark-rail.screen.tsx" "0013-web-app-architecture.md" "apps/web/README.md"; do grep -q -- "$w" .agents/skills/ui/SKILL.md \|\| echo "missing: $w"; done` | No output |
| 3 | `grep -nE "class.*\`dark\`|\`dark\` class|\.dark" .agents/skills/ui/SKILL.md` | At least one line |
| 4 | `grep -nE "grep .*apps/web/src" .agents/skills/ui/SKILL.md` | At least two lines (the hex grep and the markup grep) |
| 5 | Copy the markup grep command from the Checks section and run it at the repository root | No output (exit code 1 from grep is the expected "nothing found") |
| 6 | `grep -niE "claude|cursor|copilot" .agents/skills/ui/SKILL.md` | No output |
| 7 | `grep -niE "TODO|TBD" .agents/skills/ui/SKILL.md` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
