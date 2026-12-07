# Validation 05 · The view of a text and of an image, and the states of the view

Feature: `conversation-documents` · Epic: `01-ui-parts` · Ticket: `05-document-views`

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
| 3 | `PRE pnpm --filter @helios/ui exec vitest run src/components/document-viewer --reporter=verbose 2>&1 \| grep -cE '✓.* DocumentViewer > (shows a text as it is, Markdown and CSV included\|highlights a quote in a text across line breaks and says when it is not there\|names the image after its document and never highlights it\|is busy while the document loads\|keeps the loading lines still under reduced motion\|offers Try again when the document cannot be shown\|chooses the view by the kind of the document\|draws the highlight of a text as mark elements inside the viewer)'` | `8` (one passed line for each of: "shows a text as it is, Markdown and CSV included"; "highlights a quote in a text across line breaks and says when it is not there"; "names the image after its document and never highlights it"; "is busy while the document loads"; "keeps the loading lines still under reduced motion"; "offers Try again when the document cannot be shown"; "chooses the view by the kind of the document"; "draws the highlight of a text as mark elements inside the viewer") |
| 4 | `PRE pnpm --filter @helios/ui exec vitest run src/components/document-viewer --reporter=verbose 2>&1 \| grep -cE '✓.* DocumentViewer > (reports the number of pages and the page in view\|goes to the page it is asked for, forwards and backwards\|highlights a quote that the page breaks across lines\|reports a page with no text as a scan\|draws the highlight as mark elements inside the viewer)'` | `5` (the PDF cases of ticket 04 still pass: "reports the number of pages and the page in view"; "goes to the page it is asked for, forwards and backwards"; "highlights a quote that the page breaks across lines"; "reports a page with no text as a scan"; "draws the highlight as mark elements inside the viewer") |
| 5 | `PRE pnpm --filter @helios/ui exec tsdown --out-dir node_modules/.validation/05-document-views > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the library builds, into a folder of this ticket only) |
| 6 | `grep -cw "DocumentViewer" packages/ui/node_modules/.validation/05-document-views/index.d.ts` | `1` or more |
| 7 | `grep -c 'title: "Assistant/DocumentViewer"' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` |
| 8 | `grep -cE '^export const (Text\|Image\|Loading\|Scan\|NotShown):' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `5` |
| 9 | `grep -cE '^export const (Pdf\|CitedPassage):' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `2` (the stories of ticket 04 are still there) |
| 10 | `grep -cF 'action-list.txt' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 11 | `grep -cF 'ward-board.png' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 12 | `grep -cF 'discharge-policy-2019-scanned.pdf' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 13 | `grep -cF 'Action list.txt' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 14 | `grep -cF 'Text · 4 KB · ${ATTACHED}' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 15 | `grep -cF 'Ward board.png' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 16 | `grep -cF 'Image · 1.2 MB · ${ATTACHED}' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 17 | `grep -cF 'Discharge policy 2019, scanned.pdf' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 18 | `grep -cF 'PDF · 9 pages · ${ATTACHED}' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 19 | `grep -cF 'This page is a scan, so the passage cannot be highlighted.' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 20 | `grep -cw "ArtifactPanelNote" packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 21 | `grep -rlF 'This document cannot be shown right now.' packages/ui/src/components/document-viewer \| wc -l` | `1` or more |
| 22 | `grep -rlF "It is still attached to this conversation, and the Assistant's answer is not affected." packages/ui/src/components/document-viewer \| wc -l` | `1` or more |
| 23 | `grep -rlF 'Try again' packages/ui/src/components/document-viewer \| wc -l` | `1` or more |
| 24 | `grep -rlF 'aria-busy' packages/ui/src/components/document-viewer \| wc -l` | `1` or more |
| 25 | `grep -rlE '#[0-9a-fA-F]{6}' packages/ui/src/components/document-viewer \| wc -l` | `1` (still the one file that declares the fixed colours of a page) |
| 26 | `grep -rlE "(from\|import)[ (]*['\"]pdfjs-dist" packages/ui/src apps/web/src` | exactly one line: `packages/ui/src/components/document-viewer/pdfjs-adapter.ts` |
| 27 | `grep -rnwi 'chat' packages/ui/src/components/document-viewer \| wc -l` | `0` |
| 28 | `grep -ciE 'DocumentViewer.*(text.*image\|image.*text)' packages/ui/README.md` | `1` or more (the README says the view shows a text and an image) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: the build folder of this ticket.

```sh
rm -rf /home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/node_modules/.validation/05-document-views
```
