# Validation 01 · Attach in a conversation

Feature: `conversation-documents` · Epic: `03-attach-and-send` · Ticket: `01-attach-in-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200.

## Preconditions

- The browser window is 1440 px wide and 900 px high, and the menu is expanded. Other validators use the same stack at the same time: this validation works only in the one conversation it creates (step 1) and never opens a row of Recent. Wording of the Assistant's answers is never checked beyond what a step names.
- This validation runs on the finished feature. Attaching a document in a conversation may also open that document in a panel on the right and narrow the conversation, and a chip may be a button: none of that is checked here and none of it fails a step.
- "The composer" is the text box named "Message to the Assistant" and everything in the same box (`[data-slot="composer"]`). "The thread" is `[data-slot="split-conversation-body"]`. "Send" a message means type it in the composer and press Enter. "Disabled" means `aria-disabled="true"` or the `disabled` attribute. "The answer has ended" means the composer shows the Send button and no Stop button.
- "Attach <files>" means: click the control named "Attach" in the composer, which opens the browser's file chooser, and give the chooser the absolute paths of the files with the file upload tool (`mcp__playwright__browser_file_upload`), all the files of the step in one call. This validation cannot run without that tool: a validator that does not have `mcp__playwright__browser_file_upload` reports the first step that attaches as not executable. "A chip" is an element `[data-slot="document-chip"]`; the chip of a file is the one whose text holds the file's name. A chip "is ready" when the chip of that file in the composer has a second line that is not "Uploading…" and a control named "Remove <name>".
- Sample files, in FX = `/home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/`: `discharge-policy-2026.pdf`, `ward-board.png`, `action-list.txt`.
- Two files of this validation's own, created once before step 1: `mkdir -p /tmp/cd0301 && printf x > /tmp/cd0301/budget.xlsx && head -c 34000000 /dev/zero > /tmp/cd0301/big.pdf && ls /tmp/cd0301` prints `big.pdf` and `budget.xlsx`.
- Paste these lines at the start of every shell command that uses `docs` or `gone` (the identity is the one the web sends):

```sh
A=http://localhost:3200
T=http://localhost:5362
H=(-H "X-Organization-Id: northgate-health" -H "X-User-Id: maya" -H "X-User-Role: editor")
docs() { curl -s $A/conversations/$1 "${H[@]}" | python3 -c "import json,sys; print([[d['name'] for d in (t.get('documents') or [])] for t in json.load(sys.stdin)['turns']])"; }
gone() { curl -s -o /dev/null -w '%{http_code}\n' $T/documents/$1 "${H[@]}"; }
```

- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH="/home/andres/.nvm/versions/node/v26.13.1/bin:/usr/local/bin:/usr/bin:/bin"`. Inside the table a pipe is written `\|`; type it as a plain pipe. The `PRE` commands and the `grep` commands of steps 15 to 21 run from `/home/andres/Helios/titration/.claude/worktrees/conversation-documents`; a command may take up to ten minutes and has timed out only after that.
- If the Assistant shows a question with options during a wait, press its first option and keep waiting; that does not fail a step.
- An upload that fails ("Did not upload · Try again"), a document still uploading, the 600-page limit and the ten-document limit cannot be produced from the browser without stopping a service or very large files: steps 16 and 17 prove them by their named unit tests.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/, send "Attach check 0301: how many patients do we have?". Wait up to 30 s for the address to change | The address is `http://localhost:5374/conversations/<id>`. Note the address as ADDRESS and the id as CONV |
| 2 | Wait until the answer has ended (up to 120 s), then inspect the composer and the page | The control "Attach" is not disabled. The page shows none of these texts: "PDF, image or text", "The document stays in this conversation.", "Documents stay in this conversation." |
| 3 | In one evaluation run `(() => { const f = window.fetch; window.__docCalls = []; window.fetch = async (input, init) => { const url = typeof input === "string" ? input : (input.url ?? String(input)); const method = (init && init.method) \|\| (typeof input === "object" && input.method) \|\| "GET"; const r = await f(input, init); if (url.includes("/api/titration/documents")) window.__docCalls.push(method.toUpperCase() + " " + url + " " + r.status); return r; }; return "ok"; })()` (it only records the calls this tab makes about documents). Do not reload the page or open another address before step 14 has read the list | It returns `ok` |
| 4 | Attach `/tmp/cd0301/budget.xlsx` and `/tmp/cd0301/big.pdf` (both in one call). Wait up to 30 s for the text "was not attached" | The composer shows exactly these two lines: "budget.xlsx was not attached. Attach takes a PDF, an image or text." and "big.pdf was not attached. A document can be up to 32 MB.". The composer has no chip (no `[data-slot="document-chip"]` inside it) |
| 5 | Attach FX`action-list.txt`. Wait up to 30 s for its chip to be ready | The text "was not attached" is nowhere on the page. The composer shows "action-list.txt" with a second line that starts with "Text · " and ends with "KB", and a control named "Remove action-list.txt". The composer shows the note "PDF, image or text". The page shows "The document stays in this conversation. It is not added to your data." and does not show "Documents stay in this conversation." |
| 6 | Attach FX`discharge-policy-2026.pdf`. Wait up to 30 s for its chip to be ready | The composer has exactly two chips (`[data-slot="document-chip"]` inside it): "action-list.txt" and "discharge-policy-2026.pdf" with the second line "PDF · 12 pages" and a control named "Remove discharge-policy-2026.pdf". The page shows "Documents stay in this conversation. They are not added to your data." and does not show "The document stays in this conversation." |
| 7 | Click "Remove action-list.txt". Wait 3 s, then evaluate `window.__docCalls` | The composer no longer shows "action-list.txt" and still shows the chip "discharge-policy-2026.pdf". The page shows "The document stays in this conversation. It is not added to your data." and not "Documents stay in this conversation.". The list has exactly one entry that starts with "DELETE " and it ends with " 204"; its address ends with `/api/titration/documents/<id>`. Note that id as DOC-1 |
| 8 | Run `gone <DOC-1>` (with the lines of Preconditions pasted first) | `404` |
| 9 | Inspect the Send button, then type "According to this policy, what is the target for tests pending at discharge? Say the page." in the composer without pressing Enter and inspect it again | Disabled while the text box is empty; not disabled once the text is typed |
| 10 | Press Enter. Wait up to 30 s for the question to show in the thread | The thread shows "According to this policy, what is the target for tests pending at discharge? Say the page.". The composer's text box is empty and the composer has no chip; the page has no control whose name starts with "Remove "; the text "PDF, image or text" is nowhere on the page; the page still shows "The document stays in this conversation. It is not added to your data." |
| 11 | Wait until the answer has ended (up to 180 s). Then run `docs <CONV>` | The thread contains the text "15%" after the question. The command prints a list whose first entry is `[]` and whose last entry is `['discharge-policy-2026.pdf']` |
| 12 | Attach FX`ward-board.png`, wait up to 30 s for its chip to be ready, and read its second line. Then click "Remove ward-board.png", wait 3 s and evaluate `window.__docCalls` | Before the removal the second line starts with "Image · " and the composer shows the note "PDF, image or text". After it: the composer has no control whose name starts with "Remove " and the text "PDF, image or text" is nowhere on the page; the list has exactly two entries that start with "DELETE ", both ending with " 204" |
| 13 | Send "Attach check 0301: thank you, nothing else." and wait until the answer has ended (up to 120 s). Then run `docs <CONV>` | The command prints a list of three entries whose last entry is `[]` (the message went without a document) |
| 14 | Attach FX`action-list.txt` and wait up to 30 s for its chip to be ready. Click "Tasks" in the menu and wait up to 15 s for the address to end with `/tasks`. Wait 3 s, then evaluate `window.__docCalls` | The list has exactly three entries that start with "DELETE ", all ending with " 204". Note the id at the end of the address of the newest one as DOC-3. Then `gone <DOC-3>` prints `404`. Then open ADDRESS and wait up to 30 s for the thread: the composer has no control whose name starts with "Remove " |
| 15 | `PRE pnpm --filter @titration/web check > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 16 | `PRE pnpm --filter @titration/web exec vitest run src/stores/documents.test.ts --reporter=verbose 2>&1 \| grep -cE '✓.* documents store > (refuses a file in this order: its kind, its size, its pages, the ten of a message\|attaches the accepted files of a pick that had refused ones\|uploads a PDF that cannot be counted without its pages\|keeps the refusal lines until the next attach or the next send\|shows a file as uploading and then ready with the id of the service\|removing a document that is uploading cancels the upload\|turns a refusal of the service into its line and leaves no chip\|leaves a failed upload as failed and Try again uploads the same file\|removing an uploaded document deletes it and ignores a failed delete\|deletes the unsent documents of a composer when the person leaves\|keeps one set for Start and one for each conversation)'` | `11` (one passed line for each name; they cover the order of the refusals with the 600-page and ten-document lines, "Uploading…", the service's refusals, "Did not upload · Try again" and the deletes) |
| 17 | `PRE pnpm --filter @titration/web exec vitest run src/shell/ConversationDocuments.test.tsx --reporter=verbose 2>&1 \| grep -cE '✓.* documents in the conversation composer > (holds Send while a document is uploading or failed\|sends the ready documents with the message and empties the composer\|shows the note and the line while a document is attached and the plural line for several\|keeps the line while the conversation has a message with documents\|shows a message whose document belongs to another conversation as failed)'` | `5` |
| 18 | `PRE pnpm --filter @titration/web exec vitest run src/stores/assistant.queue.test.ts --reporter=verbose 2>&1 \| grep -cE '✓.* assistant store queue > (a waiting message carries its documents when it is sent)'` | `1` |
| 19 | `PRE pnpm --filter @titration/web test > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 20 | `grep -rn "#[0-9a-fA-F]\{6\}" apps/web/src/pages/conversation apps/web/src/stores/documents.ts apps/web/src/services/documents \| wc -l` and then `grep -rnE "<(button\|input\|select\|textarea\|table\|nav\|aside\|dialog\|kbd)\b" apps/web/src/pages/conversation apps/web/src/shell --include="*.tsx" --exclude="*.test.tsx" \| grep -v "render={" \| wc -l` | `0` and `0` |
| 21 | `grep -rciE "analysisId\|linkDocument\|listDocuments" apps/web/src/stores/documents.ts apps/web/src/services/documents/index.ts` | Two lines, each ending with `:0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the lines of Preconditions pasted first and the id of step 1 in place of `<CONV>`:

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X POST $A/conversations/delete "${H[@]}" -H "Content-Type: application/json" -d '{"ids":["<CONV>"]}'   # prints 204
rm -rf /tmp/cd0301
```
