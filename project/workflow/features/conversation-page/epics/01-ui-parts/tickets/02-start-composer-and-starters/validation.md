# Validation 02 · The Start composer and the starter tiles

Feature: `conversation-page` · Epic: `01-ui-parts` · Ticket: `02-start-composer-and-starters`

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
- Other validators run at the same time in the same folder. Do not run `pnpm --filter @helios/ui build`: step 6 builds into a folder that belongs to this ticket alone.
- No data is needed.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PRE pnpm --filter @helios/ui check > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 2 | `PRE pnpm --filter @helios/ui test > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 3 | `PRE pnpm --filter @helios/ui exec vitest run src/components/start-composer --reporter=verbose 2>&1 \| grep -cE '✓.* StartComposer > (sends the draft on Enter and from Send and never a blank one\|lets a menu of the host take Enter)'` | `2` (one passed line for each of: "sends the draft on Enter and from Send and never a blank one"; "lets a menu of the host take Enter") |
| 4 | `PRE pnpm --filter @helios/ui exec vitest run src/components/starter-tiles --reporter=verbose 2>&1 \| grep -cE '✓.* StarterTiles > (reports the tile that was picked)'` | `1` (one passed line for each of: "reports the tile that was picked") |
| 5 | `PRE pnpm --filter @helios/ui exec vitest run src/components/composer > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the existing Composer tests still pass) |
| 6 | `PRE pnpm --filter @helios/ui exec tsdown --out-dir node_modules/.validation/02-start-composer-and-starters > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the library builds, into a folder of this ticket only) |
| 7 | `grep -cw "StartComposer" packages/ui/node_modules/.validation/02-start-composer-and-starters/index.d.ts` | `1` or more |
| 8 | `grep -cw "StarterTiles" packages/ui/node_modules/.validation/02-start-composer-and-starters/index.d.ts` | `1` or more |
| 9 | `grep -cw "StarterTile" packages/ui/node_modules/.validation/02-start-composer-and-starters/index.d.ts` | `1` or more |
| 10 | `grep -c 'title: "Assistant/StartComposer"' packages/ui/src/components/start-composer/start-composer.stories.tsx` | `1` |
| 11 | `grep -cE '^export const (Default\|NoDataDate):' packages/ui/src/components/start-composer/start-composer.stories.tsx` | `2` |
| 12 | `grep -c 'title: "Assistant/StarterTiles"' packages/ui/src/components/starter-tiles/starter-tiles.stories.tsx` | `1` |
| 13 | `grep -cE '^export const (Default):' packages/ui/src/components/starter-tiles/starter-tiles.stories.tsx` | `1` |
| 14 | `grep -c 'inferred' packages/ui/src/components/start-composer/start-composer.stories.tsx` | `1` or more |
| 15 | `grep -rlF 'Ask about your lab, or say what you want to make' packages/ui/src/components/start-composer \| wc -l` | `1` or more |
| 16 | `grep -rlF 'Message to the Assistant' packages/ui/src/components/start-composer \| wc -l` | `1` or more |
| 17 | `grep -rlF 'No playbooks' packages/ui/src/components/start-composer \| wc -l` | `1` or more |
| 18 | `grep -rlF 'Data as of 2026-10-06 04:12' packages/ui/src/components/start-composer \| wc -l` | `1` or more |
| 19 | `grep -rlF 'Ways to start' packages/ui/src/components/starter-tiles \| wc -l` | `1` or more |
| 20 | `grep -rlF 'Analyse something' packages/ui/src/components/starter-tiles \| wc -l` | `1` or more |
| 21 | `grep -rlF 'Get the numbers behind a question' packages/ui/src/components/starter-tiles \| wc -l` | `1` or more |
| 22 | `grep -rlF 'Write a report' packages/ui/src/components/starter-tiles \| wc -l` | `1` or more |
| 23 | `grep -rlF 'Turn results into a document to share' packages/ui/src/components/starter-tiles \| wc -l` | `1` or more |
| 24 | `grep -rlF 'Follow up on a finding' packages/ui/src/components/starter-tiles \| wc -l` | `1` or more |
| 25 | `grep -rlF 'Give someone a task and track it' packages/ui/src/components/starter-tiles \| wc -l` | `1` or more |
| 26 | `grep -rlF 'See our data' packages/ui/src/components/starter-tiles \| wc -l` | `1` or more |
| 27 | `grep -rlF 'What we receive and how fresh it is' packages/ui/src/components/starter-tiles \| wc -l` | `1` or more |
| 28 | `grep -cw "StartComposer" packages/ui/README.md` | `1` or more |
| 29 | `grep -cw "StartComposer" .agents/skills/ui/SKILL.md` | `1` or more |
| 30 | `grep -cw "StarterTiles" packages/ui/README.md` | `1` or more |
| 31 | `grep -cw "StarterTiles" .agents/skills/ui/SKILL.md` | `1` or more |
| 32 | `grep -rnE '#[0-9a-fA-F]{6}' packages/ui/src/components/start-composer \| wc -l` | `0` |
| 33 | `grep -rnE '#[0-9a-fA-F]{6}' packages/ui/src/components/starter-tiles \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: the build folder of this ticket.

```sh
rm -rf /home/andres/Helios/titration/.claude/worktrees/conversation-page/packages/ui/node_modules/.validation/02-start-composer-and-starters
```
