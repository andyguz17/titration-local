# Validation 01 · The panel opens and closes

Feature: `conversation-documents` · Epic: `04-document-on-the-right` · Ticket: `01-open-and-close`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200.

Steps 20 to 24 need no server; run them in /home/andres/Helios/titration/.claude/worktrees/conversation-documents. No watch mode.

## Preconditions

- The browser window is 1440 px wide and 900 px high, the theme is light and the menu is expanded (if it is a rail when the page first opens, press "Expand menu" at its foot once, before step 1).
- This validation creates its own conversation (step 1). Other validators use the same stack at the same time: nothing here depends on which other conversations exist, and no row of Recent is opened. Answers of the Assistant are never compared word by word; a link the Assistant writes in an answer is never clicked.
- The validator needs the Playwright file upload tool `mcp__playwright__browser_file_upload` (steps 3, 4 and 13 choose files with it); without it the validation cannot be executed.
- Use the Playwright browser tools: navigate to open an address, snapshot to read the page, click, type, `browser_wait_for` to wait, `browser_navigate_back` for the browser's Back, and one `browser_evaluate` call for each READ.
- "The composer" is the text box named "Message to the Assistant" and the controls in the same box. "Send" a message means type it in the composer and press Enter. "The Assistant has ended" means the composer shows the button "Send" and no button "Stop"; if the Assistant shows a question with option buttons during a wait, press its first option and keep waiting.
- FILES is the folder `/home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents`. "Attach <file>" means: click the button "Attach" in the composer and, when the file chooser opens, give it the absolute path `FILES/<file>` with the file upload tool `mcp__playwright__browser_file_upload`; for two files give both paths in the same call.
- "The panel" is the element with `data-slot="split-artifact"`; "no panel" means there is no such element. "The column" is the element with `data-slot="split-conversation"`. "The menu" is the element with `data-slot="sidebar"`.
- "A chip" is an element with `data-slot="document-chip"`. A "composer chip" is a chip in the composer's box; a "thread chip" is a chip above a message in the thread. "Click the chip of <file>" means click on the file name inside that chip, never on its remove control.
- READ is this evaluation, run as it is, in one `browser_evaluate` call:

```js
(() => {
  const q = (s) => document.querySelector(s);
  const flat = (e) => e.innerText.replace(/\s+/g, " ").trim();
  const panel = q('[data-slot="split-artifact"]');
  const params = new URLSearchParams(location.search);
  return {
    path: location.pathname,
    document: params.get("document"),
    page: params.get("page"),
    cite: params.get("cite"),
    panel: panel ? flat(panel).slice(0, 300) : null,
    column: Math.round(q('[data-slot="split-conversation"]').getBoundingClientRect().width),
    split: Math.round(q('[data-slot="split"]').getBoundingClientRect().width),
    menu: q('[data-slot="sidebar"]').getAttribute("data-state"),
    chips: [...document.querySelectorAll('[data-slot="document-chip"]')].map((chip) => ({
      text: flat(chip),
      where: chip.closest('[data-slot="split-conversation-foot"]') ? "composer" : "thread",
      open: chip.hasAttribute("data-open"),
    })),
  };
})()
```

- "Narrow" means `column` is 439, 440 or 441 and `split` is larger than `column`. "Full width" means `column` and `split` differ by 1 at most.
- "Marked" means the chip carries the attribute `data-open` (`[data-slot="document-chip"][data-open]`): READ answers `open` true for it. "Not marked" means `open` is false.
- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH="/home/andres/.nvm/versions/node/v26.13.1/bin:/usr/local/bin:/usr/bin:/bin"`.
- Inside the table a pipe is written `\|`; type it as a plain pipe. A command may take up to ten minutes; it has timed out only after that.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/, type "Panel check: how many patients do we have?" in the composer and press Enter. Wait up to 30 s for the address to change | The address is `http://localhost:5374/conversations/<id>`. Note it as ADDRESS and the `<id>` as ID |
| 2 | Wait until the Assistant has ended (up to 120 s), then READ | `document`, `page` and `cite` are null; `panel` is null; full width; `menu` is `expanded`; `chips` is empty |
| 3 | Attach `discharge-policy-2026.pdf`. Wait up to 30 s for the address to contain `document=`, then READ and take a snapshot | `document` is not empty: note it as DOC-PDF. `cite` is null and `page` is null or `1`. `panel` contains "discharge-policy-2026.pdf"; the snapshot shows the panel as a region named "Document" with a button "Close". Narrow. `menu` is `collapsed`. `chips` has one chip, `where` `composer`, whose text contains "discharge-policy-2026.pdf" and "PDF · 12 pages", and it is marked |
| 4 | Attach `action-list.txt`. Wait up to 30 s for a second composer chip whose text contains "action-list.txt" and "Text ·", wait 3 s more, then READ | `document` is still DOC-PDF and `panel` still contains "discharge-policy-2026.pdf" (attaching did not replace what was open). The chip of the PDF is marked and the chip of `action-list.txt` is not marked |
| 5 | Click the chip of `action-list.txt`, wait up to 10 s for the panel to contain "action-list.txt", then READ | `document` is not empty and is not DOC-PDF: note it as DOC-TXT. `cite` is null. `panel` contains "action-list.txt" and does not contain "discharge-policy-2026.pdf" (one thing at a time). The chip of `action-list.txt` is marked and the chip of the PDF is not marked. Narrow |
| 6 | Click "Close" in the panel, wait 2 s, then READ | `document` is DOC-PDF; `panel` contains "discharge-policy-2026.pdf"; the chip of the PDF is marked and the chip of `action-list.txt` is not; narrow |
| 7 | Click "Close" in the panel, wait 2 s, then READ | `document`, `page` and `cite` are null; `panel` is null; full width; no chip is marked; `menu` is `expanded` |
| 8 | Click the chip of `action-list.txt` and wait up to 10 s for the panel. Then click the button "Remove action-list.txt", wait 2 s, and READ | `panel` is null and `document` is null; full width; `chips` has one chip, the PDF's, not marked |
| 9 | Click the chip of `discharge-policy-2026.pdf`, wait up to 10 s for the panel, then READ | `document` is DOC-PDF; `panel` contains "discharge-policy-2026.pdf"; the chip is marked; narrow; `menu` is `collapsed` |
| 10 | Press the browser's Back, wait 2 s, then READ | `path` is `/conversations/ID`; `document` is null; `panel` is null; full width. The question "Panel check: how many patients do we have?" is still shown |
| 11 | In one evaluation run `history.forward()`, wait 2 s, then READ | `document` is DOC-PDF; `panel` contains "discharge-policy-2026.pdf"; the chip is marked |
| 12 | Open `ADDRESS?document=00000000-0000-4000-8000-000000000000&page=2&cite=c9`. Wait up to 30 s for the question "Panel check: how many patients do we have?", wait 5 s more, then READ | `path` is `/conversations/ID`; `document`, `page` and `cite` are null (the unknown id was dropped from the address); `panel` is null; full width |
| 13 | Attach `discharge-policy-2026.pdf` and `action-list.txt` in one go (both paths in the same upload). Wait up to 30 s until the composer has two chips and neither reads "Uploading…", wait 5 s more, then READ | `document` is not empty. Exactly one of the two chips is marked, and `panel` contains the file name of that chip and not the other file name (the first to finish opened, the other did not replace it). Narrow |
| 14 | Click "Close" in the panel, wait 2 s, then READ | `document` is null; `panel` is null; full width; no chip is marked |
| 15 | Send "Panel check: in one sentence, what are these two documents?". Wait up to 30 s for two thread chips, then wait until the Assistant has ended (up to 180 s; the turn may end with an answer, a question or a failed status, any of them is right). READ and take a snapshot | Two chips have `where` `thread`: one contains "discharge-policy-2026.pdf", the other "action-list.txt"; there is no composer chip; neither thread chip has a remove control (no button named "Remove discharge-policy-2026.pdf" or "Remove action-list.txt"). If a panel is open, click "Close" until there is none; then `document` is null and no chip is marked |
| 16 | Click the thread chip of `discharge-policy-2026.pdf`, wait up to 10 s for the panel, then READ | `document` is not empty: note it as SENT-PDF. `panel` contains "discharge-policy-2026.pdf"; the thread chip of the PDF is marked and the one of `action-list.txt` is not; narrow; `menu` is `collapsed` |
| 17 | Click the thread chip of `action-list.txt`, wait up to 10 s for the panel to contain "action-list.txt", then READ. Then click "Close", wait 2 s and READ again | First READ: `document` is not SENT-PDF; `panel` contains "action-list.txt" and not "discharge-policy-2026.pdf"; the chip of `action-list.txt` is marked and the PDF's is not. Second READ: `document` is SENT-PDF; `panel` contains "discharge-policy-2026.pdf"; the PDF's chip is marked and the other is not |
| 18 | Reload the page. Wait up to 30 s for the panel, then READ | `document` is SENT-PDF; `panel` contains "discharge-policy-2026.pdf"; the thread chip of the PDF is marked; narrow |
| 19 | Click "Close" in the panel, wait 2 s, then READ. Then open `ADDRESS?document=SENT-PDF&page=4&cite=c1`, wait up to 30 s for the text "Page 4 of 12" in the panel, wait 3 s more and READ again | First READ: `document` is null; `panel` is null; full width; no chip is marked; `menu` is `expanded` (after a reload there is nothing to bring back). Second READ: `document` is SENT-PDF and `page` is `4`; `panel` contains "discharge-policy-2026.pdf"; narrow. `cite` is not judged in the browser (step 21 covers it) |
| 20 | `PRE pnpm --filter @titration/web check > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 21 | `PRE pnpm --filter @titration/web exec vitest run src/shell/ConversationDocumentPanel.test.tsx --reporter=verbose 2>&1 \| grep -cE '✓.* document on the right > (opens the document the address names\|marks only the chip of the open document\|Close with nothing before gives the full width\|Close goes back through what was opened, by kind and id\|opens the first upload to finish and leaves it open when another finishes\|opens nothing on Start\|an uploading or failed chip opens nothing\|removing the chip of the open document closes it and forgets it\|drops a document that is not of this conversation\|keeps the address while the conversation is being opened\|carries page and cite through untouched\|shows the menu as a rail only while something is open and keeps the choice of the person)'` | `12` (one passed line for each of the twelve names) |
| 22 | `PRE pnpm --filter @titration/web exec vitest run src/shell/boundary.test.ts src/shell/ConversationPage.test.tsx > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 23 | `grep -rnE '#[0-9a-fA-F]{6}' apps/web/src/pages/conversation apps/web/src/shell \| wc -l` | `0` |
| 24 | `grep -rnE "<(button\|input\|select\|textarea\|table\|nav\|aside\|dialog\|kbd)\b" apps/web/src/pages/conversation apps/web/src/shell --include="*.tsx" --exclude="*.test.tsx" \| grep -v "render={" \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Replace ID with the id noted in step 1; deleting the conversation deletes its documents.

```sh
python3 -c '
import json, urllib.request
H = {"X-Organization-Id": "northgate-health", "X-User-Id": "maya", "Content-Type": "application/json"}
urllib.request.urlopen(urllib.request.Request("http://localhost:3200/conversations/delete", json.dumps({"ids": ["ID"]}).encode(), H, method="POST"))
print("deleted")
'
```
