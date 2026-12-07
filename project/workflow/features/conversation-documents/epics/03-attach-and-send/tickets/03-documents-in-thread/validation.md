# Validation 03 · Documents in the thread

Feature: `conversation-documents` · Epic: `03-attach-and-send` · Ticket: `03-documents-in-thread`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200.

## Preconditions

- The browser window is 1440 px wide and 900 px high, and the menu is expanded. Other validators use the same stack at the same time: this validation works only in the three conversations it creates (steps 1, 6 and 9) and never opens a row of Recent. Wording of the Assistant's answers is never checked beyond what a step names.
- This validation runs on the finished feature. Attaching a document in a conversation may also open it in a panel on the right and narrow the conversation; a chip in the thread may be a button that opens its document; an answer may hold links. None of that is checked here and none of it fails a step. Never click a chip.
- "The composer" is the text box named "Message to the Assistant" and everything in the same box. "The thread" is `[data-slot="split-conversation-body"]`. "Send" a message means type it in the composer and press Enter. "The answer has ended" means the composer shows the Send button and no Stop button. "Working" means the composer shows the Stop button. "The work line" of a turn is the button inside an element with `data-slot="trace"`; the last one in the thread belongs to the last turn.
- "Attach <files>" means: click the control named "Attach" in the composer, which opens the browser's file chooser, and give the chooser the absolute paths of the files with the file upload tool (`mcp__playwright__browser_file_upload`), all the files of the step in one call. This validation cannot run without that tool: a validator that does not have `mcp__playwright__browser_file_upload` reports the first step that attaches as not executable. "A chip" is an element `[data-slot="document-chip"]`; the chip of a file is the one whose text holds the file's name. A chip "is ready" when the chip of that file in the composer has a second line that is not "Uploading…" and a control named "Remove <name>".
- Sample files, in FX = `/home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/`: `discharge-policy-2026.pdf` (12 pages), `discharge-policy-2025.pdf` (10 pages), `action-list.txt`.
- PLACE(name, question) is this one evaluation, with the two texts in place of NAME and QUESTION; it says where the first chip of the thread that holds that name sits: `((name, question) => { const body = document.querySelector('[data-slot="split-conversation-body"]'); const t = body.innerText; const chips = [...body.querySelectorAll('[data-slot="document-chip"]')]; const el = chips.find((e) => e.textContent.includes(name)); const r = el ? el.getBoundingClientRect() : null; const b = body.getBoundingClientRect(); return { chips: chips.length, chip: t.indexOf(name), question: t.indexOf(question), right: r ? (r.left + r.right) / 2 > (b.left + b.right) / 2 : null, remove: el ? [...el.querySelectorAll("button")].filter((x) => (x.getAttribute("aria-label") || x.textContent || "").trim().startsWith("Remove")).length : null, text: el ? el.innerText : null }; })("NAME", "QUESTION")`. "PLACE is good" means: `chip` is 0 or more, `chip` is smaller than `question`, `right` is `true`, and `remove` is 0 (the chip holds no control inside it, so no remove control). `chips` is the number of chips in the thread.
- The long request, used to keep the Assistant working: "For our patients, list the ten most common conditions, the ten most common medications and the ten most common procedures, each with its count, and then the number of encounters per year."
- Steps 9 and 10 must be done while the Assistant is still working. If the Stop button is already gone before the message of step 9 could be sent, redo step 9 from its start in a new conversation (the earlier one is added to Teardown); only a third miss is a failure.
- If the Assistant shows a question with options during a wait, press its first option and keep waiting; that does not fail a step.
- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH="/home/andres/.nvm/versions/node/v26.13.1/bin:/usr/local/bin:/usr/bin:/bin"`. Inside the table a pipe is written `\|`; type it as a plain pipe. The `PRE` commands and the `grep` commands of steps 12 to 19 run from `/home/andres/Helios/titration/.claude/worktrees/conversation-documents`; a command may take up to ten minutes and has timed out only after that.

## Steps

Part A · one document, the line, a reload

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/, send "Thread check 0303: how many patients do we have?". Wait up to 30 s for the address to change, then until the answer has ended (up to 120 s) | The address is `http://localhost:5374/conversations/<id>`; note it as ADDRESS-A and the id as CONV-A. The work line of the turn starts with "Worked for ". The thread has no chip (no `[data-slot="document-chip"]`) |
| 2 | Attach FX`discharge-policy-2026.pdf` and wait up to 30 s for its chip to be ready. Send "According to this policy, what is the target for tests pending at discharge? Say the page.". Wait up to 30 s for the question to show in the thread, then run PLACE("discharge-policy-2026.pdf", "According to this policy") at once, without waiting for the answer | PLACE is good, `chips` is 1 and `text` holds "PDF · 12 pages". The page has no control whose name starts with "Remove " |
| 3 | Wait until the answer has ended (up to 180 s), then read the last work line and the thread | The last work line starts with "Read the document · worked for " and ends with "s". The thread contains the text "15%" after the question |
| 4 | Read the first work line of the thread (the turn of step 1) | It starts with "Worked for " and does not contain "Read" |
| 5 | Reload the page and wait up to 30 s for the question "According to this policy" to show. Run PLACE("discharge-policy-2026.pdf", "According to this policy") and PLACE("discharge-policy-2026.pdf", "Thread check 0303") | The first PLACE is good. In the second, `chip` is greater than `question` (the first message has no chip). In the first, `chips` is 1 and `text` holds "PDF · 12 pages"; the last work line still starts with "Read the document · worked for "; the page has no control whose name starts with "Remove " |

Part B · two documents

| # | Do | Expect |
|---|---|---|
| 6 | Open http://localhost:5374/ and wait up to 30 s for the composer. Attach FX`discharge-policy-2026.pdf` and FX`discharge-policy-2025.pdf` (both in one call) and wait up to 30 s for both chips to be ready. Send "What changed in the target for tests pending at discharge between these two policies? Say the document and the page for each.". Wait up to 30 s for the address to change and the question to show in the thread | The address is `http://localhost:5374/conversations/<id>`; note the id as CONV-B |
| 7 | Run PLACE("discharge-policy-2026.pdf", "What changed in the target") and PLACE("discharge-policy-2025.pdf", "What changed in the target") | Both are good and `chips` is 2. The `text` of the first holds "PDF · 12 pages" and of the second "PDF · 10 pages". The page has no control whose name starts with "Remove " |
| 8 | Wait until the answer has ended (up to 240 s), then read the work line | It starts with "Read 2 documents · worked for " and ends with "s" |

Part C · a message that waits

| # | Do | Expect |
|---|---|---|
| 9 | Open http://localhost:5374/ and send the long request. Wait up to 30 s for the address to change; note the id as CONV-C. While working: attach FX`action-list.txt`, wait up to 30 s for its chip to be ready, and send "Queue check 0303: who follows up pending results, according to this list?" | One waiting message shows at the end of the thread (an element `[data-slot="queued-message"]` with the word "Waiting" and a button "Send now"). Inside that element there is one chip (`[data-slot="document-chip"]`) holding "action-list.txt" and a second line starting with "Text · ", and "action-list.txt" comes before "Queue check 0303" in the element's text. The composer's text box is empty and the page has no control named "Remove action-list.txt" |
| 10 | While still working, press "Send now". Wait up to 30 s until no "Send now" button is left | "Queue check 0303: who follows up pending results, according to this list?" is the last question of the thread, without "Waiting" |
| 11 | Run PLACE("action-list.txt", "Queue check 0303") | PLACE is good. The page has no control whose name starts with "Remove " |

Part D · offline

| # | Do | Expect |
|---|---|---|
| 12 | `PRE pnpm --filter @titration/web check > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 13 | `PRE pnpm --filter @titration/web exec vitest run src/shell/AssistantTurnDocuments.test.tsx --reporter=verbose 2>&1 \| grep -cE '✓.* AssistantTurnDocuments > (draws one chip for each document the turn stored\|draws nothing for a turn without documents)'` | `2` |
| 14 | `PRE pnpm --filter @titration/web exec vitest run src/shell/trace.test.tsx --reporter=verbose 2>&1 \| grep -cE '✓.* trace labels > (reads Read the document when the turn read one document\|reads Read N documents when the turn read several\|keeps Worked for N s when no document was read\|leaves the live line unchanged while a document is read)'` | `4` |
| 15 | `PRE pnpm --filter @titration/web exec vitest run src/shell/ConversationDocuments.test.tsx --reporter=verbose 2>&1 \| grep -cE '✓.* documents in the thread > (puts the chips above the question and the trace line under it\|shows the chips of a waiting message above its text)'` | `2` |
| 16 | `PRE pnpm --filter @titration/web test > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 17 | `PRE pnpm --filter @helios/ui exec vitest run src/components/queued-message > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 18 | `grep -c "DocumentChip" apps/web/README.md` | `1` or more |
| 19 | `grep -rn "#[0-9a-fA-F]\{6\}" apps/web/src/pages/conversation apps/web/src/shell/AssistantTurnDocuments.tsx apps/web/src/shell/trace.ts \| wc -l` and then `grep -rnE "<(button\|input\|select\|textarea\|table\|nav\|aside\|dialog\|kbd)\b" apps/web/src/pages/conversation apps/web/src/shell --include="*.tsx" --exclude="*.test.tsx" \| grep -v "render={" \| wc -l` | `0` and `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the ids noted in steps 1, 6 and 9 (and of any conversation a repeat of step 9 left) in place of the three placeholders:

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X POST http://localhost:3200/conversations/delete -H "X-Organization-Id: northgate-health" -H "X-User-Id: maya" -H "X-User-Role: editor" -H "Content-Type: application/json" -d '{"ids":["<CONV-A>","<CONV-B>","<CONV-C>"]}'   # prints 204
```
