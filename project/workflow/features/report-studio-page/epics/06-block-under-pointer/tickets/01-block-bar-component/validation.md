# Validation 01 · The block of a page with its bar

Feature: `report-studio-page` · Epic: `06-block-under-pointer` · Ticket: `01-block-bar-component`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/report-studio-page.
```

Ready when: `ls packages/ui/package.json` prints the path.

## Preconditions

- The dependencies are installed (`ls node_modules/.pnpm` lists entries). Nothing else.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` | Exit 0 |
| 2 | `pnpm --filter @helios/ui test` | Exit 0; no failed test |
| 3 | `pnpm --filter @helios/ui build` | Exit 0 |
| 4 | `pnpm --filter @helios/ui fidelity -- --all` | Exit 0; no difference above the tolerance reported, in light and in dark |
| 5 | `grep -rl "Take out of the report" packages/ui/src/components --include=*.tsx` | Lists one component file that is not a story, a fixture or a test, and beside it in the same folder a `*.stories.tsx` and a `*.test.tsx`; that folder also holds a `*.fixture.tsx` (`ls` it) |
| 6 | In the component file of step 5: `grep -c "Move up" <file>`, `grep -c "Move down" <file>` | Each prints 1 or more |
| 7 | `grep -rn "From the analysis\|Written by the Assistant" packages/ui/src/components --include=*.tsx \| grep -vE "\.(stories\|fixture\|test)\.tsx"` | No output (the labels are given by the caller, not held by the component) |
| 8 | In the test file of step 5: `grep -cE "Move up\|Move down\|Take out of the report" <file>` and `grep -ciE "hover\|focus" <file>` and `grep -ciE "disabled" <file>` | Each prints 1 or more (the tests cover the three buttons, the pointer or focus, and the off form) |
| 9 | In the stories file of step 5: `grep -c "From the analysis" <file>`, `grep -c "Written by the Assistant" <file>`, `grep -c "inferred" <file>` | Each prints 1 or more |
| 10 | `grep -rnE "shadow-(sm\|md\|lg\|xl)" <component file of step 5>` | No output |
| 11 | `grep -niE "Take out of the report\|block of a page\|bar of controls" .agents/skills/ui/SKILL.md` | At least one line in the component table |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
