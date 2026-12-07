# Validation 02 · The composers with documents

Feature: `conversation-documents` · Epic: `01-ui-parts` · Ticket: `02-composer-documents`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/conversation-documents.
```

Ready when: `PRE pnpm --version` prints a version number.

## Preconditions

- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH="/home/andres/.nvm/versions/node/v26.13.1/bin:/usr/local/bin:/usr/bin:/bin"`.
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- Every command runs from `/home/andres/Helios/titration/.claude/worktrees/conversation-documents`. A command may take up to ten minutes; it has timed out only after that.
- Other validators run at the same time in the same folder. Do not run `pnpm --filter @helios/ui build`: step 5 builds into a folder that belongs to this ticket alone.
- No data is needed.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PRE pnpm --filter @helios/ui check > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 2 | `PRE pnpm --filter @helios/ui test > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 3 | `PRE pnpm --filter @helios/ui exec vitest run src/components/composer --reporter=verbose 2>&1 \| grep -cE '✓.* Composer > (hands the chosen files to Attach and lets the same file be chosen again\|opens a file picker for several files of the accepted kinds\|announces each refused file in one status region)'` | `3` (one passed line for each of: "hands the chosen files to Attach and lets the same file be chosen again"; "opens a file picker for several files of the accepted kinds"; "announces each refused file in one status region") |
| 4 | `PRE pnpm --filter @helios/ui exec vitest run src/components/start-composer --reporter=verbose 2>&1 \| grep -cE '✓.* StartComposer > (hands the chosen files to Attach unless Attach is disabled\|sends the draft on Enter and from Send and never a blank one\|disables Send when the host says so\|lets a menu of the host take Enter)'` | `4` (one passed line for each of: "hands the chosen files to Attach unless Attach is disabled"; "sends the draft on Enter and from Send and never a blank one"; "disables Send when the host says so"; "lets a menu of the host take Enter") |
| 5 | `PRE pnpm --filter @helios/ui exec tsdown --out-dir node_modules/.validation/02-composer-documents > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the library builds, into a folder of this ticket only) |
| 6 | `grep -owE "ComposerDocuments\|ComposerRefusals\|ComposerRefusal\|ComposerAttach\|ComposerNote\|ComposerFootnote" packages/ui/node_modules/.validation/02-composer-documents/index.d.ts \| sort -u \| wc -l` | `6` |
| 7 | `grep -c 'title: "Assistant/Composer"' packages/ui/src/components/composer/composer.stories.tsx` | `1` |
| 8 | `grep -cE '^export const (WithDocument\|WithDocuments\|DocumentUploading\|RefusedFiles\|DocumentFailed):' packages/ui/src/components/composer/composer.stories.tsx` | `5` |
| 9 | `grep -c 'title: "Assistant/StartComposer"' packages/ui/src/components/start-composer/start-composer.stories.tsx` | `1` |
| 10 | `grep -cE '^export const (Default\|NoDataDate\|WithDocument):' packages/ui/src/components/start-composer/start-composer.stories.tsx` | `3` |
| 11 | `grep -cF 'PDF, image or text' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 12 | `grep -cF 'PDF, image or text' packages/ui/src/components/start-composer/start-composer.stories.tsx` | `1` or more |
| 13 | `grep -cF 'The document stays in this conversation. It is not added to your data.' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 14 | `grep -cF 'Documents stay in this conversation. They are not added to your data.' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 15 | `grep -cF 'The document stays in this conversation. It is not added to your data.' packages/ui/src/components/start-composer/start-composer.stories.tsx` | `1` or more |
| 16 | `grep -cF 'Discharge policy 2026.pdf' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 17 | `grep -cF 'Committee minutes, September.pdf' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 18 | `grep -cF 'Ward board.png' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 19 | `grep -cF 'Action list.txt' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 20 | `grep -cF 'Does our rate of tests pending at discharge meet the target in this policy?' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 21 | `grep -cF 'Did the committee agree on who follows up?' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 22 | `grep -cF 'Budget 2026.xlsx' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 23 | `grep -cF 'Attach takes a PDF, an image or text.' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 24 | `grep -cF 'Ward scans.pdf' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 25 | `grep -cF 'A document can be up to 32 MB.' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 26 | `grep -cF 'was not attached.' packages/ui/src/components/composer/composer.stories.tsx` | `1` or more |
| 27 | `grep -cF 'Discharge policy 2026.pdf' packages/ui/src/components/start-composer/start-composer.stories.tsx` | `1` or more |
| 28 | `grep -cF '2 playbooks' packages/ui/src/components/start-composer/start-composer.stories.tsx` | `1` or more |
| 29 | `grep -cw "DocumentChip" packages/ui/src/components/composer/composer.stories.tsx` | `1` or more (the chips are the chip of ticket 01) |
| 30 | `grep -cw "ComposerDocuments" packages/ui/README.md` | `1` or more |
| 31 | `grep -cw "ComposerAttach" packages/ui/README.md` | `1` or more |
| 32 | `grep -cw "ComposerDocuments" .agents/skills/ui/SKILL.md` | `1` or more |
| 33 | `grep -cw "ComposerAttach" .agents/skills/ui/SKILL.md` | `1` or more |
| 34 | `grep -rnE '#[0-9a-fA-F]{6}' packages/ui/src/components/composer \| wc -l` | `0` |
| 35 | `grep -rnE '#[0-9a-fA-F]{6}' packages/ui/src/components/start-composer \| wc -l` | `0` |
| 36 | `grep -rnwi 'chat' packages/ui/src/components/composer/composer.stories.tsx packages/ui/src/components/start-composer/start-composer.stories.tsx \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: the build folder of this ticket.

```sh
rm -rf /home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/node_modules/.validation/02-composer-documents
```
