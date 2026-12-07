# Validation 04 · The view of a PDF

Feature: `conversation-documents` · Epic: `01-ui-parts` · Ticket: `04-pdf-view`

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
- Other validators run at the same time in the same folder. Do not run `pnpm --filter @helios/ui build`: step 4 builds into a folder that belongs to this ticket alone.
- No data is needed.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PRE pnpm --filter @helios/ui check > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 2 | `PRE pnpm --filter @helios/ui test > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 3 | `PRE pnpm --filter @helios/ui exec vitest run src/components/document-viewer --reporter=verbose 2>&1 \| grep -cE '✓.* (DocumentViewer > (reports the number of pages and the page in view\|goes to the page it is asked for, forwards and backwards\|draws a page only when it comes into view, with no cap on pages\|highlights a quote that the page breaks across lines\|says when the quote is not on the page and highlights nothing\|reports a page with no text as a scan\|draws the highlight as mark elements inside the viewer)\|countPdfPages > counts the pages of the sample documents\|Sample documents > hold the cited sentences on their pages and no text in the scan)'` | `9` (one passed line for each of the `DocumentViewer` cases "reports the number of pages and the page in view"; "goes to the page it is asked for, forwards and backwards"; "draws a page only when it comes into view, with no cap on pages"; "highlights a quote that the page breaks across lines"; "says when the quote is not on the page and highlights nothing"; "reports a page with no text as a scan"; "draws the highlight as mark elements inside the viewer"; and for "countPdfPages > counts the pages of the sample documents" and "Sample documents > hold the cited sentences on their pages and no text in the scan") |
| 4 | `PRE pnpm --filter @helios/ui exec tsdown --out-dir node_modules/.validation/04-pdf-view > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the library builds, into a folder of this ticket only) |
| 5 | `grep -cw "DocumentViewer" packages/ui/node_modules/.validation/04-pdf-view/index.d.ts` | `1` or more |
| 6 | `grep -cw "countPdfPages" packages/ui/node_modules/.validation/04-pdf-view/index.d.ts` | `1` or more |
| 7 | `grep -c 'title: "Assistant/DocumentViewer"' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` |
| 8 | `grep -cE '^export const (Pdf\|CitedPassage):' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `2` |
| 9 | `grep -cF 'discharge-policy-2026.pdf' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 10 | `grep -cF 'PDF · 12 pages · attached to this conversation' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 11 | `grep -cF 'No more than 15% of discharges may leave with at least one test still pending.' packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 12 | `grep -cw "ArtifactPanelPages" packages/ui/src/components/document-viewer/document-viewer.stories.tsx` | `1` or more |
| 13 | `ls packages/ui/fixtures/documents \| grep -cxE 'discharge-policy-2026\.pdf\|discharge-policy-2025\.pdf\|discharge-policy-2019-scanned\.pdf\|ward-board\.png\|action-list\.txt'` | `5` |
| 14 | `grep -oE 'discharge-policy-2026\.pdf\|discharge-policy-2025\.pdf\|discharge-policy-2019-scanned\.pdf\|ward-board\.png\|action-list\.txt' packages/ui/fixtures/documents/README.md \| sort -u \| wc -l` | `5` |
| 15 | `find packages/ui/fixtures/documents -type f -size +300k \| wc -l` | `0` |
| 16 | `for f in discharge-policy-2026 discharge-policy-2025 discharge-policy-2019-scanned; do head -c 5 packages/ui/fixtures/documents/$f.pdf; echo; done \| grep -cx '%PDF-'` | `3` |
| 17 | `head -c 4 packages/ui/fixtures/documents/ward-board.png \| tail -c 3` | `PNG` |
| 18 | `grep -c '' packages/ui/fixtures/documents/action-list.txt` | `14` |
| 19 | `grep -cxF 'Laboratory Stewardship Committee' packages/ui/fixtures/documents/action-list.txt` | `1` |
| 20 | `grep -cxF '2. Follow-up of pending results stays with the' packages/ui/fixtures/documents/action-list.txt` | `1` |
| 21 | `grep -cxF '4. The target for 2027 is discussed in December.' packages/ui/fixtures/documents/action-list.txt` | `1` |
| 22 | `grep -c '"pdfjs-dist"' packages/ui/package.json` | `1` |
| 23 | `grep -rlE "(from\|import)[ (]*['\"]pdfjs-dist" packages/ui/src apps/web/src` | exactly one line: `packages/ui/src/components/document-viewer/pdfjs-adapter.ts` |
| 24 | `ls docs/decisions \| grep -cE '^[0-9]{4}-document-viewer-pdfjs\.md$'` | `1` |
| 25 | `grep -c 'document-viewer-pdfjs.md' docs/decisions/README.md` | `1` or more |
| 26 | `grep -ciw 'adapter' docs/decisions/*-document-viewer-pdfjs.md` | `1` or more |
| 27 | `grep -ciw 'worker' docs/decisions/*-document-viewer-pdfjs.md` | `1` or more |
| 28 | `grep -ci 'into view' docs/decisions/*-document-viewer-pdfjs.md` | `1` or more |
| 29 | `grep -ciE 'both themes\|light and dark' docs/decisions/*-document-viewer-pdfjs.md` | `1` or more |
| 30 | `grep -ci 'highlight' docs/decisions/*-document-viewer-pdfjs.md` | `1` or more |
| 31 | `grep -rlE '#[0-9a-fA-F]{6}' packages/ui/src/components/document-viewer \| wc -l` | `1` (the one file that declares the fixed colours of a page) |
| 32 | `grep -owE "DocumentViewer\|countPdfPages" packages/ui/README.md \| sort -u \| wc -l` | `2` |
| 33 | `grep -owE "DocumentViewer\|countPdfPages" .agents/skills/ui/SKILL.md \| sort -u \| wc -l` | `2` |
| 34 | `git diff --name-only origin/main...HEAD -- packages/ui/src/components/document-view \| wc -l` | `0` (the existing `DocumentView` is untouched on this branch) |
| 35 | `grep -cw "DocumentView" packages/ui/node_modules/.validation/04-pdf-view/index.d.ts` | `1` or more (the existing `DocumentView` is still exported) |
| 36 | `grep -rlw 'mark' packages/ui/src/components/document-viewer \| wc -l` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: the build folder of this ticket.

```sh
rm -rf /home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/node_modules/.validation/04-pdf-view
```
