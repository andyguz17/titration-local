# Validation 01 · A Markdown writing surface in the component library

Feature: `report-workbook` · Epic: `05-source` · Ticket: `01-markdown-writing-surface`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/report-workbook.
```

Ready when: the folder exists.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui exec vitest run src/components/markdown-source 2>&1 \| grep -E 'Tests +' \| tail -1` | `passed` with a count of 1 or more, no `failed`; the count is 5 or more |
| 2 | `grep -c "MarkdownSource" packages/ui/src/index.ts` | `1` or more |
| 3 | `ls packages/ui/src/components/markdown-source/ \| grep -c "stories"` | `1` or more |
| 4 | `grep -rc "@helios/ui/code\|/code'" packages/ui/src/components/markdown-source/ \| grep -vc ":0"` | `0` |
| 5 | `grep -rEc "#[0-9a-fA-F]{6}\b" packages/ui/src/components/markdown-source/ \| grep -vc ":0"` | `0` |
| 6 | `pnpm --filter @helios/ui check 2>&1 \| grep -ci "error"` | `0` |
| 7 | `pnpm --filter @helios/ui build 2>&1 \| tail -2; echo "exit=$?"` | `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
