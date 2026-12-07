# Validation 03 · The frame of the panel on the right

Feature: `conversation-documents` · Epic: `01-ui-parts` · Ticket: `03-panel-frame`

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
| 3 | `PRE pnpm --filter @helios/ui exec vitest run src/components/artifact-panel --reporter=verbose 2>&1 \| grep -cE '✓.* ArtifactPanel > (reports Close from the control named Close\|steps to the previous and to the next page\|disables Previous page on the first page and Next page on the last\|scrolls the body and never the head)'` | `4` (one passed line for each of: "reports Close from the control named Close"; "steps to the previous and to the next page"; "disables Previous page on the first page and Next page on the last"; "scrolls the body and never the head") |
| 4 | `PRE pnpm --filter @helios/ui exec vitest run src/components/split > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the existing Split tests still pass) |
| 5 | `PRE pnpm --filter @helios/ui exec tsdown --out-dir node_modules/.validation/03-panel-frame > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the library builds, into a folder of this ticket only) |
| 6 | `grep -owE "ArtifactPanel\|ArtifactPanelHead\|ArtifactPanelBody\|ArtifactPanelPages\|ArtifactPanelNote" packages/ui/node_modules/.validation/03-panel-frame/index.d.ts \| sort -u \| wc -l` | `5` |
| 7 | `grep -owE "Split\|SplitConversation\|SplitConversationBody\|SplitConversationFoot\|SplitArtifact" packages/ui/node_modules/.validation/03-panel-frame/index.d.ts \| sort -u \| wc -l` | `5` |
| 8 | `grep -c 'title: "Patterns/ArtifactPanel"' packages/ui/src/components/artifact-panel/artifact-panel.stories.tsx` | `1` |
| 9 | `grep -cE '^export const (Document\|FirstPage\|LastPage\|NoPages\|WithNote):' packages/ui/src/components/artifact-panel/artifact-panel.stories.tsx` | `5` |
| 10 | `grep -c 'inferred' packages/ui/src/components/artifact-panel/artifact-panel.stories.tsx` | `1` or more |
| 11 | `grep -cE '^export const (Default\|ArtifactClosed\|WithPanel):' packages/ui/src/components/split/split.stories.tsx` | `3` |
| 12 | `grep -cw "ArtifactPanel" packages/ui/src/components/split/split.stories.tsx` | `1` or more |
| 13 | `grep -cF 'Discharge policy 2026.pdf' packages/ui/src/components/artifact-panel/artifact-panel.stories.tsx` | `1` or more |
| 14 | `grep -cF 'PDF · 12 pages · attached to this conversation' packages/ui/src/components/artifact-panel/artifact-panel.stories.tsx` | `1` or more |
| 15 | `grep -cF 'Ward board.png' packages/ui/src/components/artifact-panel/artifact-panel.stories.tsx` | `1` or more |
| 16 | `grep -cF 'Image · 1.2 MB · attached to this conversation' packages/ui/src/components/artifact-panel/artifact-panel.stories.tsx` | `1` or more |
| 17 | `grep -cF 'Discharge policy 2019, scanned.pdf' packages/ui/src/components/artifact-panel/artifact-panel.stories.tsx` | `1` or more |
| 18 | `grep -cF 'PDF · 9 pages · attached to this conversation' packages/ui/src/components/artifact-panel/artifact-panel.stories.tsx` | `1` or more |
| 19 | `grep -cF 'This page is a scan, so the passage cannot be highlighted.' packages/ui/src/components/artifact-panel/artifact-panel.stories.tsx` | `1` or more |
| 20 | `grep -rlF 'Previous page' packages/ui/src/components/artifact-panel \| wc -l` | `1` or more |
| 21 | `grep -rlF 'Next page' packages/ui/src/components/artifact-panel \| wc -l` | `1` or more |
| 22 | `grep -rlE 'Page .+ of ' packages/ui/src/components/artifact-panel \| wc -l` | `1` or more |
| 23 | `grep -cw "ArtifactPanel" packages/ui/README.md` | `1` or more |
| 24 | `grep -cw "ArtifactPanel" .agents/skills/ui/SKILL.md` | `1` or more |
| 25 | `grep -rnE '#[0-9a-fA-F]{6}' packages/ui/src/components/artifact-panel \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: the build folder of this ticket.

```sh
rm -rf /home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/node_modules/.validation/03-panel-frame
```
