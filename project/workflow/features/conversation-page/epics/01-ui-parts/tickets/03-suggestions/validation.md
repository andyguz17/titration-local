# Validation 03 · Suggestions of what to ask next

Feature: `conversation-page` · Epic: `01-ui-parts` · Ticket: `03-suggestions`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/conversation-page.
```

Ready when: `PRE pnpm --version` prints a version number.

## Preconditions

- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH="/home/andres/.nvm/versions/node/v26.13.1/bin:/usr/local/bin:/usr/bin:/bin"`.
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- Every command runs from `/home/andres/Helios/titration/.claude/worktrees/conversation-page`. A command may take up to ten minutes; it has timed out only after that.
- Other validators run at the same time in the same folder. Do not run `pnpm --filter @helios/ui build`: step 4 builds into a folder that belongs to this ticket alone.
- No data is needed.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PRE pnpm --filter @helios/ui check > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 2 | `PRE pnpm --filter @helios/ui test > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 3 | `PRE pnpm --filter @helios/ui exec vitest run src/components/suggestions --reporter=verbose 2>&1 \| grep -cE '✓.* Suggestions > (shows at most three\|calls back with the text of the one picked\|draws nothing when there are none)'` | `3` (one passed line for each of: "shows at most three"; "calls back with the text of the one picked"; "draws nothing when there are none") |
| 4 | `PRE pnpm --filter @helios/ui exec tsdown --out-dir node_modules/.validation/03-suggestions > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the library builds, into a folder of this ticket only) |
| 5 | `grep -cw "Suggestions" packages/ui/node_modules/.validation/03-suggestions/index.d.ts` | `1` or more |
| 6 | `grep -c 'title: "Assistant/Suggestions"' packages/ui/src/components/suggestions/suggestions.stories.tsx` | `1` |
| 7 | `grep -cE '^export const (Default\|Two):' packages/ui/src/components/suggestions/suggestions.stories.tsx` | `2` |
| 8 | `grep -rlF 'You could ask next' packages/ui/src/components/suggestions \| wc -l` | `1` or more |
| 9 | `grep -rlF 'How many of them left with a test still pending?' packages/ui/src/components/suggestions \| wc -l` | `1` or more |
| 10 | `grep -rlF 'Split it by hospital' packages/ui/src/components/suggestions \| wc -l` | `1` or more |
| 11 | `grep -rlF 'Compare with Q2' packages/ui/src/components/suggestions \| wc -l` | `1` or more |
| 12 | `grep -rlF 'Show contamination by unit' packages/ui/src/components/suggestions \| wc -l` | `1` or more |
| 13 | `grep -rlF 'Create a task to add the collector to the data' packages/ui/src/components/suggestions \| wc -l` | `1` or more |
| 14 | `grep -cw "Suggestions" packages/ui/README.md` | `1` or more |
| 15 | `grep -cw "Suggestions" .agents/skills/ui/SKILL.md` | `1` or more |
| 16 | `grep -rnE '#[0-9a-fA-F]{6}' packages/ui/src/components/suggestions \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: the build folder of this ticket.

```sh
rm -rf /home/andres/Helios/titration/.claude/worktrees/conversation-page/packages/ui/node_modules/.validation/03-suggestions
```
