# Validation 02 · Attach on Start

Feature: `conversation-documents` · Epic: `03-attach-and-send` · Ticket: `02-attach-on-start`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200.

## Preconditions

- The browser window is 1440 px wide and 900 px high, and the menu is expanded. Other validators use the same stack at the same time: this validation works only on Start and in the one conversation it creates (step 9) and never opens a row of Recent. Wording of the Assistant's answers is never checked beyond what a step names.
- This validation runs on the finished feature. In the conversation of step 9 a chip may be a button and the answer may hold links: none of that is checked here and none of it fails a step.
- "The composer" is the text box named "Message to the Assistant" and everything in the same box. "The note" is the text of `[data-slot="start-composer-note"]`, empty when there is no such element. "The thread" is `[data-slot="split-conversation-body"]`. "Disabled" means `aria-disabled="true"` or the `disabled` attribute. "The answer has ended" means the composer shows the Send button and no Stop button.
- "Attach <files>" means: click the control named "Attach" in the composer, which opens the browser's file chooser, and give the chooser the absolute paths of the files with the file upload tool (`mcp__playwright__browser_file_upload`), all the files of the step in one call. This validation cannot run without that tool: a validator that does not have `mcp__playwright__browser_file_upload` reports the first step that attaches as not executable. "A chip" is an element `[data-slot="document-chip"]`; the chip of a file is the one whose text holds the file's name. A chip "is ready" when the chip of that file in the composer has a second line that is not "Uploading…" and a control named "Remove <name>".
- Sample files, in FX = `/home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/`: `discharge-policy-2026.pdf`, `ward-board.png`.
- One file of this validation's own, created once before step 1: `mkdir -p /tmp/cd0302 && printf x > /tmp/cd0302/budget.xlsx && ls /tmp/cd0302` prints `budget.xlsx`.
- Paste these lines at the start of every shell command that uses `docs` or `gone` (the identity is the one the web sends):

```sh
A=http://localhost:3200
T=http://localhost:5362
H=(-H "X-Organization-Id: northgate-health" -H "X-User-Id: maya" -H "X-User-Role: editor")
docs() { curl -s $A/conversations/$1 "${H[@]}" | python3 -c "import json,sys; print([sorted(d['name'] for d in (t.get('documents') or [])) for t in json.load(sys.stdin)['turns']])"; }
gone() { curl -s -o /dev/null -w '%{http_code}\n' $T/documents/$1 "${H[@]}"; }
```

- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH="/home/andres/.nvm/versions/node/v26.13.1/bin:/usr/local/bin:/usr/bin:/bin"`. Inside the table a pipe is written `\|`; type it as a plain pipe. The `PRE` commands and the `grep` commands of steps 12 to 15 run from `/home/andres/Helios/titration/.claude/worktrees/conversation-documents`; a command may take up to ten minutes and has timed out only after that.
- If the Assistant shows a question with options during a wait, press its first option and keep waiting; that does not fail a step.
- A document still uploading and an upload that fails cannot be produced from the browser without stopping a service: step 13 proves that Send waits by its named unit test.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374/ and wait up to 30 s for the composer | The page shows "What are we working on today?". The control "Attach" is not disabled. The note is empty or starts with "Data as of ". The page shows none of these texts: "PDF, image or text", "The document stays in this conversation.", "Documents stay in this conversation." |
| 2 | In one evaluation run `(() => { const f = window.fetch; window.__docCalls = []; window.fetch = async (input, init) => { const url = typeof input === "string" ? input : (input.url ?? String(input)); const method = (init && init.method) \|\| (typeof input === "object" && input.method) \|\| "GET"; const r = await f(input, init); if (url.includes("/api/titration/documents")) window.__docCalls.push(method.toUpperCase() + " " + url + " " + r.status); return r; }; return "ok"; })()` (it only records the calls this tab makes about documents). Do not reload the page or open another address before step 6 has read the list | It returns `ok` |
| 3 | Attach `/tmp/cd0302/budget.xlsx`. Wait up to 30 s for the text "was not attached" | The composer shows "budget.xlsx was not attached. Attach takes a PDF, an image or text." and has no chip (no `[data-slot="document-chip"]` inside it). The note is still empty or starts with "Data as of ", and the exact text "PDF, image or text" is nowhere on the page |
| 4 | Attach FX`discharge-policy-2026.pdf` and FX`ward-board.png` (both in one call). Wait up to 30 s for both chips to be ready | The text "was not attached" is nowhere on the page. The composer has exactly two chips (`[data-slot="document-chip"]` inside it): "discharge-policy-2026.pdf" with "PDF · 12 pages" and "ward-board.png" with a second line that starts with "Image · ", and the controls "Remove discharge-policy-2026.pdf" and "Remove ward-board.png". The note reads "PDF, image or text" and the text "Data as of" is not in the composer. The page shows "Documents stay in this conversation. They are not added to your data." and not "The document stays in this conversation.". The address is still `http://localhost:5374/`, the greeting "What are we working on today?" is still shown and the page has no element `[data-slot="split-artifact"]` |
| 5 | Click "Remove ward-board.png". Wait 3 s, then evaluate `window.__docCalls` | The composer no longer shows "ward-board.png" and still shows the chip "discharge-policy-2026.pdf". The page shows "The document stays in this conversation. It is not added to your data." and not "Documents stay in this conversation.". The list has exactly one entry that starts with "DELETE " and it ends with " 204" |
| 6 | Click "Tasks" in the menu and wait up to 15 s for the address to end with `/tasks`. Wait 3 s, then evaluate `window.__docCalls` | The list has exactly two entries that start with "DELETE ", both ending with " 204"; the address of the newest one ends with `/api/titration/documents/<id>`. Note that id as DOC-2 |
| 7 | Run `gone <DOC-2>` (with the lines of Preconditions pasted first) | `404` |
| 8 | Open http://localhost:5374/ and wait up to 30 s for the composer | The composer has no chip; the note is empty or starts with "Data as of "; the page shows neither "PDF, image or text" nor "The document stays in this conversation." |
| 9 | Attach FX`discharge-policy-2026.pdf` and FX`ward-board.png` (both in one call) and wait up to 30 s for both chips to be ready. Inspect the Send button. Then type "According to this policy, what is the target for tests pending at discharge? Say the page." in the composer, inspect Send again and press Enter. Wait up to 30 s for the address to change | Send is disabled while the text box is empty and not disabled once the text is typed. The address is `http://localhost:5374/conversations/<id>`; note the id as CONV. The thread shows the question "According to this policy, what is the target for tests pending at discharge? Say the page."; the greeting is no longer shown |
| 10 | Run `docs <CONV>` | `[['discharge-policy-2026.pdf', 'ward-board.png']]` |
| 11 | Wait until the answer has ended (up to 240 s), then read the thread, the work line of the turn (the button inside `[data-slot="trace"]`) and the composer | The thread has two chips (`[data-slot="document-chip"]`), one holding "discharge-policy-2026.pdf" and one holding "ward-board.png"; the work line's text starts with "Read"; the thread contains the text "15%". The composer has no control whose name starts with "Remove ", and the page shows "The document stays in this conversation. It is not added to your data." |
| 12 | `PRE pnpm --filter @titration/web check > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 13 | `PRE pnpm --filter @titration/web exec vitest run src/shell/StartPage.test.tsx --reporter=verbose 2>&1 \| grep -cE '✓.* Start > documents > (sends the first message with its documents\|shows what Attach accepts in place of the data date while a document is attached\|shows the line under the composer while a document is attached\|holds Send on Start while a document is uploading or failed\|deletes the unsent documents when the person leaves Start)'` | `5` |
| 14 | `PRE pnpm --filter @titration/web test > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the tests of the move from Start to the conversation included) |
| 15 | `grep -rn "#[0-9a-fA-F]\{6\}" apps/web/src/pages/conversation \| wc -l` and then `grep -rnE "<(button\|input\|select\|textarea\|table\|nav\|aside\|dialog\|kbd)\b" apps/web/src/pages/conversation apps/web/src/shell --include="*.tsx" --exclude="*.test.tsx" \| grep -v "render={" \| wc -l` | `0` and `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the lines of Preconditions pasted first and the id of step 9 in place of `<CONV>`:

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X POST $A/conversations/delete "${H[@]}" -H "Content-Type: application/json" -d '{"ids":["<CONV>"]}'   # prints 204
rm -rf /tmp/cd0302
```
