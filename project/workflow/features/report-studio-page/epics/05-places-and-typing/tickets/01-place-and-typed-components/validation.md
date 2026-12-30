# Validation 01 · The place for text and the typed text

Feature: `report-studio-page` · Epic: `05-places-and-typing` · Ticket: `01-place-and-typed-components`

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
| 5 | `grep -rl "Typed by you" packages/ui/src --include=*.tsx` | At least three files in one component folder: the component, a `*.stories.tsx` and a `*.test.tsx`; that folder also holds a `*.fixture.tsx` (`ls` it) |
| 6 | `grep -rn "Typed by you" packages/ui/src --include=*.test.tsx` and `grep -rnE "onBlur\|blur\|leav" packages/ui/src/components --include=*.test.tsx -l` | The first prints at least one line; the second lists a test file in the folder of step 5 or in the folder of the place for text (the tests cover leaving the field) |
| 7 | `grep -rnE "cursor-text\|border-dashed" packages/ui/src/components --include=*.tsx -l` | Lists a component file of the place for text whose folder holds a `*.fixture.tsx`, a `*.stories.tsx` and a `*.test.tsx` |
| 8 | `grep -rnE "Write an opening here\|Write what you want the committee to decide" packages/ui/src --include=*.tsx --include=*.ts \| grep -vE "\.(stories\|fixture\|test)\.tsx"` | No output (the sentences of the places are not in a component) |
| 9 | `grep -rnE "inferred" packages/ui/src/components --include=*.stories.tsx -l` | Lists the stories file of the typed text or of the place for text (the off form or the open form is tagged) |
| 10 | `grep -niE "place for text\|typed text\|Typed by you" .agents/skills/ui/SKILL.md` | At least one line for the place for text and one for the typed text |
| 11 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test` | Exit 0 both |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
