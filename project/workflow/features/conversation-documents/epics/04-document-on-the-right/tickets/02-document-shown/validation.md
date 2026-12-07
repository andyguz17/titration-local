# Validation 02 · The document shown

Feature: `conversation-documents` · Epic: `04-document-on-the-right` · Ticket: `02-document-shown`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200.

Steps 17 to 22 need no server; run them in /home/andres/Helios/titration/.claude/worktrees/conversation-documents. No watch mode.

## Preconditions

- The browser window is 1440 px wide and 900 px high and the theme is light (the button "Light theme" of the top bar is the pressed one; press it if not).
- This validation creates its own conversation (step 1). Other validators use the same stack at the same time: nothing here depends on which other conversations exist, and no row of Recent is opened. Answers of the Assistant are never compared word by word; a link the Assistant writes in an answer is never clicked.
- The validator stops nothing, so a Titration service that does not answer cannot be produced in the browser. The browser steps prove the path from loading to shown; the state of a document that cannot be shown, with "Try again", is proven by the named unit tests of step 18.
- The validator needs the Playwright file upload tool `mcp__playwright__browser_file_upload` (steps 3 and 6 choose files with it); without it the validation cannot be executed.
- Use the Playwright browser tools: navigate to open an address, snapshot to read the page, click, type, `browser_wait_for` to wait, and one `browser_evaluate` call for each of WATCH, READ, SCROLL, INK and IMAGE.
- "The composer" is the text box named "Message to the Assistant" and the controls in the same box. "Send" a message means type it in the composer and press Enter. "The Assistant has ended" means the composer shows the button "Send" and no button "Stop"; if the Assistant shows a question with option buttons during a wait, press its first option and keep waiting.
- FILES is the folder `/home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents`. "Attach <file>" means: click the button "Attach" in the composer and, when the file chooser opens, give it the absolute path `FILES/<file>` with the file upload tool `mcp__playwright__browser_file_upload`; for two files give both paths in the same call.
- "The panel" is the element with `data-slot="split-artifact"`. "A chip" is an element with `data-slot="document-chip"`; a "composer chip" is a chip in the composer's box, a "thread chip" is a chip above a message in the thread. "Click the chip of <file>" means click on the file name inside that chip, never on its remove control.
- PDF pages are drawn on a canvas: no step judges pixels, and no step judges whether a passage is highlighted (`mark` elements inside the viewer belong to epic 05 and may be present). A step that reads the text of a page says when it is skipped.
- `<size>` is a number followed by a space and `KB` or `MB` (for example `2 KB` or `1.2 MB`).
- WATCH, run once where step 2 says:

```js
(() => {
  window.__sawBusy = false;
  const busy = '[data-slot="split-artifact"][aria-busy="true"], [data-slot="split-artifact"] [aria-busy="true"]';
  new MutationObserver(() => {
    if (document.querySelector(busy)) window.__sawBusy = true;
  }).observe(document.body, { subtree: true, childList: true, attributes: true });
  return "watching";
})()
```

- READ:

```js
(() => {
  const panel = document.querySelector('[data-slot="split-artifact"]');
  const params = new URLSearchParams(location.search);
  const text = panel ? panel.innerText.replace(/\s+/g, " ").trim() : "";
  const control = (name) => {
    const found = panel && [...panel.querySelectorAll("button")].find((b) => (b.getAttribute("aria-label") ?? b.innerText.trim()) === name);
    if (!found) return "absent";
    return found.disabled || found.getAttribute("aria-disabled") === "true" ? "disabled" : "enabled";
  };
  const known = ["3.2 Tests pending at discharge", "Laboratory Stewardship Committee", "Action list, September 2026", "attached to this conversation"];
  return {
    document: params.get("document"),
    page: params.get("page"),
    head: text.slice(0, 160),
    pageLine: (text.match(/Page \d+ of \d+/) ?? [null])[0],
    length: text.length,
    finds: known.filter((entry) => text.includes(entry)),
    previous: control("Previous page"),
    next: control("Next page"),
    close: control("Close"),
    tryAgain: control("Try again"),
    busy: !!panel && (panel.matches('[aria-busy="true"]') || !!panel.querySelector('[aria-busy="true"]')),
    canvases: panel ? panel.querySelectorAll("canvas").length : 0,
    entries: history.length,
    sawBusy: window.__sawBusy === true,
  };
})()
```

- SCROLL (it moves the pages to their end):

```js
(() => {
  const panel = document.querySelector('[data-slot="split-artifact"]');
  const regions = [panel, ...panel.querySelectorAll("*")].filter((e) => e.scrollHeight > e.clientHeight + 40 && /auto|scroll/.test(getComputedStyle(e).overflowY));
  const region = regions.sort((a, b) => b.scrollHeight - a.scrollHeight)[0];
  if (!region) return "no scroll region";
  region.scrollTop = region.scrollHeight;
  return "scrolled";
})()
```

- INK (the colours of a text document):

```js
(() => {
  const panel = document.querySelector('[data-slot="split-artifact"]');
  const walker = document.createTreeWalker(panel, NodeFilter.SHOW_TEXT);
  let node;
  let element = null;
  while ((node = walker.nextNode())) {
    if (node.textContent.includes("Laboratory Stewardship Committee")) { element = node.parentElement; break; }
  }
  if (!element) return "text not found";
  let paper = element;
  while (paper && /rgba\(0, 0, 0, 0\)|transparent/.test(getComputedStyle(paper).backgroundColor)) paper = paper.parentElement;
  return {
    dark: document.documentElement.classList.contains("dark"),
    ink: getComputedStyle(element).color,
    paper: paper ? getComputedStyle(paper).backgroundColor : null,
    paperInPanel: !!paper && paper !== panel && panel.contains(paper),
    face: getComputedStyle(element).fontFamily,
    whiteSpace: getComputedStyle(element).whiteSpace,
  };
})()
```

- IMAGE:

```js
(() => {
  const panel = document.querySelector('[data-slot="split-artifact"]');
  const named = (e) => e.getAttribute("alt") ?? e.getAttribute("aria-label");
  const image = [...panel.querySelectorAll('img, [role="img"]')].find((e) => named(e) === "ward-board.png");
  if (!image) return "image not found";
  const outer = panel.getBoundingClientRect();
  const box = image.getBoundingClientRect();
  return {
    inside: box.width > 0 && box.height > 0 && box.left >= outer.left - 1 && box.right <= outer.right + 1 && box.top >= outer.top - 1 && box.bottom <= outer.bottom + 1,
    width: Math.round(box.width),
    natural: image.naturalWidth ?? null,
    source: (image.getAttribute("src") ?? "").slice(0, 5),
  };
})()
```

- "The image is whole" means IMAGE answers `inside` true; and, when `natural` is a number, `natural` is over 0, `width` is not over `natural` + 1, and `source` is `blob:` or `data:`.
- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH="/home/andres/.nvm/versions/node/v26.13.1/bin:/usr/local/bin:/usr/bin:/bin"`.
- Inside the table a pipe is written `\|`; type it as a plain pipe. A command may take up to ten minutes; it has timed out only after that.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/, type "Document check: how many patients do we have?" in the composer and press Enter. Wait up to 30 s for the address to change | The address is `http://localhost:5374/conversations/<id>`. Note it as ADDRESS and the `<id>` as ID |
| 2 | Wait until the Assistant has ended (up to 120 s). Run WATCH | It answers `watching`; there is no panel |
| 3 | Attach `discharge-policy-2026.pdf`. Wait up to 30 s for the text "Page 1 of 12" in the panel, then READ | `head` contains "discharge-policy-2026.pdf" and "PDF · 12 pages · attached to this conversation"; `pageLine` is "Page 1 of 12"; `previous` is `disabled`, `next` is `enabled`, `close` is `enabled`, `tryAgain` is `absent`; `canvases` is 1 or more; `sawBusy` is true (the loading state showed before the document) and `busy` is false; `document` is not empty: note it as DOC-PDF; `page` is null or `1`. Note `entries` as E0 |
| 4 | Click "Next page" three times, one second apart. Wait up to 10 s for the text "Page 4 of 12", then READ | `pageLine` is "Page 4 of 12"; `page` is `4`; `document` is DOC-PDF; `previous` and `next` are `enabled`; `entries` equals E0 (no history entry was added). If `length` is over 300 (the view exposes the text of its pages), `finds` includes "3.2 Tests pending at discharge"; with a shorter text this part is skipped |
| 5 | Run SCROLL, wait 2 s, and repeat it up to five times until the panel reads "Page 11 of 12" or "Page 12 of 12". If it reads "Page 11 of 12", click "Next page" once. Wait up to 10 s for "Page 12 of 12", then READ | SCROLL answered `scrolled`. `pageLine` is "Page 12 of 12"; `page` is `12`; `next` is `disabled` and `previous` is `enabled`; `entries` equals E0 |
| 6 | Attach `action-list.txt` and `ward-board.png` in one go (both paths in the same upload). Wait up to 30 s until the composer has three chips and none reads "Uploading…", then READ | `head` still contains "discharge-policy-2026.pdf" and `document` is DOC-PDF |
| 7 | Click the chip of `action-list.txt`. Wait up to 10 s for the text "Laboratory Stewardship Committee" in the panel, then READ, then INK | READ: `head` contains "action-list.txt" and "Text · <size> · attached to this conversation"; `finds` includes "Laboratory Stewardship Committee" and "Action list, September 2026"; `pageLine` is null; `previous` and `next` are `absent`; `close` is `enabled`; `canvases` is 0; `page` is null. INK: `dark` is false; `face` contains "mono" (in any case); `whiteSpace` starts with `pre`; `paperInPanel` is true. Note `ink` and `paper` as LIGHT-INK and LIGHT-PAPER |
| 8 | Click "Dark theme" in the top bar, wait 1 s and run INK. Then click "Light theme" | `dark` is true; `ink` equals LIGHT-INK and `paper` equals LIGHT-PAPER (the document keeps its colours in the dark theme) |
| 9 | Click the chip of `discharge-policy-2026.pdf`. Wait up to 10 s for the text "Page 1 of 12", then READ. Then list the network requests of the page (`browser_network_requests`) whose address contains `/api/titration/documents/` and ends with `/content` | READ: `pageLine` is "Page 1 of 12", `document` is DOC-PDF, `previous` is `disabled`. Requests: exactly two, to two different addresses, both answered 200; one of them contains DOC-PDF (the PDF was asked once though it was opened twice) |
| 10 | Click the chip of `ward-board.png`. Wait up to 10 s for the text "ward-board.png" in the panel, wait 2 s more, then READ, then IMAGE | READ: `head` contains "ward-board.png" and "Image · <size> · attached to this conversation"; `pageLine` is null; `previous` and `next` are `absent`; `close` is `enabled`. The image is whole |
| 11 | Take a snapshot of the panel and read the browser console messages (`browser_console_messages`) | The panel has no button and no link whose name contains "Download", "Zoom" or "Search". No console message contains "discharge-policy", "action-list", "ward-board" or DOC-PDF |
| 12 | Send "Document check: in one sentence, what is on the ward board?". Wait up to 30 s for three thread chips, then wait until the Assistant has ended (up to 180 s; the turn may end with an answer, a question or a failed status, any of them is right) | Three thread chips show above the message: "discharge-policy-2026.pdf", "action-list.txt" and "ward-board.png" |
| 13 | Reload the page and wait up to 30 s for the question "Document check: in one sentence, what is on the ward board?". If a panel is open, click "Close" until there is none. Click the thread chip of `ward-board.png`, wait up to 10 s for the text "ward-board.png" in the panel, wait 2 s more, then READ, then IMAGE | READ: `head` contains "ward-board.png" and "Image · <size> · attached to this conversation"; `document` is not empty: note it as SENT-IMG. The image is whole |
| 14 | Reload the page. Wait up to 30 s for the text "ward-board.png" in the panel, wait 2 s more, then READ, then IMAGE | READ: `document` is SENT-IMG; `head` contains "ward-board.png" and "Image · <size> · attached to this conversation"; `pageLine` is null. The image is whole (it is still open after the reload) |
| 15 | Click the thread chip of `discharge-policy-2026.pdf`, wait up to 10 s for the text "Page 1 of 12", then READ and note `document` as SENT-PDF. Open `ADDRESS?document=SENT-PDF&page=4`, wait up to 30 s for the text "Page 4 of 12", wait 3 s more, then READ | Second READ: `pageLine` is "Page 4 of 12"; `page` is `4`; `document` is SENT-PDF; `head` contains "discharge-policy-2026.pdf" and "PDF · 12 pages · attached to this conversation"; `previous` and `next` are `enabled`. If `length` is over 300, `finds` includes "3.2 Tests pending at discharge"; with a shorter text this part is skipped. Note `entries` as E1 |
| 16 | Click "Next page" once, wait up to 10 s for the text "Page 5 of 12", then READ | `pageLine` is "Page 5 of 12"; `page` is `5`; `entries` equals E1 |
| 17 | `PRE pnpm --filter @titration/web check > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 18 | `PRE pnpm --filter @titration/web exec vitest run src/shell/ConversationDocumentShown.test.tsx --reporter=verbose 2>&1 \| grep -cE '✓.* document shown > (shows the not-shown state when the fetch fails and Try again fetches again\|shows the not-shown state when the service answers 404 or 503\|shows the loading state while the content is fetched)'` | `3` (the document that cannot be shown, with "Try again", and the loading state: scenario S5, which the browser steps cannot produce) |
| 19 | `PRE pnpm --filter @titration/web exec vitest run src/shell/ConversationDocumentShown.test.tsx --reporter=verbose 2>&1 \| grep -cE '✓.* document shown > (opens a PDF on the page the address names and on page 1 without one\|fetches the content of a document once while the page is open\|shows the head of a PDF with its pages and page stepping\|shows the head of an image with its size and no page stepping\|shows the head of a text with its size and no page stepping\|replaces the page in the address when the page in view changes, with no new history entry)'` | `6` (one passed line for each of the six names) |
| 20 | `PRE pnpm --filter @titration/web exec vitest run src/services/documents/index.test.ts --reporter=verbose 2>&1 \| grep -cE '✓.* documents service > reads the content of a document as bytes with the identity headers'` | `1` |
| 21 | `PRE pnpm --filter @titration/web exec vitest run src/shell/boundary.test.ts > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 22 | `grep -rnE '#[0-9a-fA-F]{6}' apps/web/src/pages/conversation apps/web/src/shell \| wc -l; grep -rnE "<(button\|input\|select\|textarea\|table\|nav\|aside\|dialog\|kbd)\b" apps/web/src/pages/conversation apps/web/src/shell --include="*.tsx" --exclude="*.test.tsx" \| grep -v "render={" \| wc -l; grep -rl "pdfjs-dist" apps/web/src apps/web/package.json \| wc -l` | Three lines, each `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Make sure the theme is light again ("Light theme" in the top bar). Replace ID with the id noted in step 1; deleting the conversation deletes its documents.

```sh
python3 -c '
import json, urllib.request
H = {"X-Organization-Id": "northgate-health", "X-User-Id": "maya", "Content-Type": "application/json"}
urllib.request.urlopen(urllib.request.Request("http://localhost:3200/conversations/delete", json.dumps({"ids": ["ID"]}).encode(), H, method="POST"))
print("deleted")
'
```
