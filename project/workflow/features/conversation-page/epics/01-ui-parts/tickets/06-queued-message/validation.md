# Validation 06 · A message that waits

Feature: `conversation-page` · Epic: `01-ui-parts` · Ticket: `06-queued-message`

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
| 3 | `PRE pnpm --filter @helios/ui exec vitest run src/components/queued-message --reporter=verbose 2>&1 \| grep -cE '✓.* QueuedMessage > (asks to send it now\|asks to remove it)'` | `2` (one passed line for each of: "asks to send it now"; "asks to remove it") |
| 4 | `PRE pnpm --filter @helios/ui exec tsdown --out-dir node_modules/.validation/06-queued-message > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the library builds, into a folder of this ticket only) |
| 5 | `grep -cw "QueuedMessage" packages/ui/node_modules/.validation/06-queued-message/index.d.ts` | `1` or more |
| 6 | `grep -c 'title: "Assistant/QueuedMessage"' packages/ui/src/components/queued-message/queued-message.stories.tsx` | `1` |
| 7 | `grep -cE '^export const (Default\|TwoWaiting):' packages/ui/src/components/queued-message/queued-message.stories.tsx` | `2` |
| 8 | `grep -c 'inferred' packages/ui/src/components/queued-message/queued-message.stories.tsx` | `1` or more |
| 9 | `grep -rlF 'Waiting' packages/ui/src/components/queued-message \| wc -l` | `1` or more |
| 10 | `grep -rlF 'Send now' packages/ui/src/components/queued-message \| wc -l` | `1` or more |
| 11 | `grep -rlF 'Remove' packages/ui/src/components/queued-message \| wc -l` | `1` or more |
| 12 | `grep -rlF 'only for women' packages/ui/src/components/queued-message \| wc -l` | `1` or more |
| 13 | `grep -rlF 'and by age' packages/ui/src/components/queued-message \| wc -l` | `1` or more |
| 14 | `grep -cw "QueuedMessage" packages/ui/README.md` | `1` or more |
| 15 | `grep -cw "QueuedMessage" .agents/skills/ui/SKILL.md` | `1` or more |
| 16 | `grep -rnE '#[0-9a-fA-F]{6}' packages/ui/src/components/queued-message \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: the build folder of this ticket.

```sh
rm -rf /home/andres/Helios/titration/.claude/worktrees/conversation-page/packages/ui/node_modules/.validation/06-queued-message
```
