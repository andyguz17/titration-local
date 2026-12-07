# Validation 01 · The document chip

Feature: `conversation-documents` · Epic: `01-ui-parts` · Ticket: `01-document-chip`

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
| 3 | `PRE pnpm --filter @helios/ui exec vitest run src/components/document-chip --reporter=verbose 2>&1 \| grep -cE '✓.* DocumentChip > (words the second line for a PDF, an image and text\|maps each accepted media type to its kind\|has a remove control named after the document only when it can be removed\|offers Try again only when the upload failed\|opens from the chip and never from Remove or Try again\|keeps the spinner still under reduced motion\|marks its root with the slot and with data-open only when open)'` | `7` (one passed line for each of: "words the second line for a PDF, an image and text"; "maps each accepted media type to its kind"; "has a remove control named after the document only when it can be removed"; "offers Try again only when the upload failed"; "opens from the chip and never from Remove or Try again"; "keeps the spinner still under reduced motion"; "marks its root with the slot and with data-open only when open") |
| 4 | `PRE pnpm --filter @helios/ui exec tsdown --out-dir node_modules/.validation/01-document-chip > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the library builds, into a folder of this ticket only) |
| 5 | `grep -cw "DocumentChip" packages/ui/node_modules/.validation/01-document-chip/index.d.ts` | `1` or more |
| 6 | `grep -cw "documentChipDetail" packages/ui/node_modules/.validation/01-document-chip/index.d.ts` | `1` or more |
| 7 | `grep -cw "documentKind" packages/ui/node_modules/.validation/01-document-chip/index.d.ts` | `1` or more |
| 8 | `grep -owE "DOCUMENT_MEDIA_TYPES\|DOCUMENT_EXTENSIONS\|DOCUMENT_ACCEPT\|DOCUMENT_MAX_BYTES\|formatFileSize" packages/ui/node_modules/.validation/01-document-chip/index.d.ts \| sort -u \| wc -l` | `5` |
| 9 | `grep -c 'title: "Assistant/DocumentChip"' packages/ui/src/components/document-chip/document-chip.stories.tsx` | `1` |
| 10 | `grep -cE '^export const (Pdf\|Image\|Text\|Removable\|Uploading\|Failed\|Open\|PagesUnknown):' packages/ui/src/components/document-chip/document-chip.stories.tsx` | `8` |
| 11 | `grep -c 'inferred' packages/ui/src/components/document-chip/document-chip.stories.tsx` | `1` or more |
| 12 | `grep -rlF 'Discharge policy 2026.pdf' packages/ui/src/components/document-chip \| wc -l` | `1` or more |
| 13 | `grep -rlF 'Ward board.png' packages/ui/src/components/document-chip \| wc -l` | `1` or more |
| 14 | `grep -rlF 'Action list.txt' packages/ui/src/components/document-chip \| wc -l` | `1` or more |
| 15 | `grep -rlF 'PDF · 12 pages' packages/ui/src/components/document-chip \| wc -l` | `1` or more |
| 16 | `grep -rlF 'PDF · 1 page' packages/ui/src/components/document-chip \| wc -l` | `1` or more |
| 17 | `grep -rlF 'Image · 1.2 MB' packages/ui/src/components/document-chip \| wc -l` | `1` or more |
| 18 | `grep -rlF 'Text · 4 KB' packages/ui/src/components/document-chip \| wc -l` | `1` or more |
| 19 | `grep -rlF 'Uploading…' packages/ui/src/components/document-chip \| wc -l` | `1` or more |
| 20 | `grep -rlF 'Did not upload' packages/ui/src/components/document-chip \| wc -l` | `1` or more |
| 21 | `grep -rlF 'Try again' packages/ui/src/components/document-chip \| wc -l` | `1` or more |
| 22 | `grep -cw "DocumentChip" packages/ui/README.md` | `1` or more |
| 23 | `grep -cw "DocumentChip" .agents/skills/ui/SKILL.md` | `1` or more |
| 24 | `test -e packages/ui/src/components/attach && echo present \|\| echo gone` | `gone` |
| 25 | `grep -owE "AttachRow\|AttachItem" packages/ui/README.md .agents/skills/ui/SKILL.md packages/ui/src/index.ts \| wc -l` | `0` |
| 26 | `grep -rnE '#[0-9a-fA-F]{6}' packages/ui/src/components/document-chip \| wc -l` | `0` |
| 27 | `grep -c 'data-slot="document-chip"' packages/ui/src/components/document-chip/document-chip.tsx` | `1` or more |
| 28 | `grep -c 'data-open' packages/ui/src/components/document-chip/document-chip.tsx` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: the build folder of this ticket.

```sh
rm -rf /home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/node_modules/.validation/01-document-chip
```
