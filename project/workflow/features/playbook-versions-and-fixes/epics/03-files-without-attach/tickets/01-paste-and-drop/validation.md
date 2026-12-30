# Validation 01 · Paste and drop

Feature: `playbook-versions-and-fixes` · Epic: `03-files-without-attach` · Ticket: `01-paste-and-drop`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3600/health` prints `200`.

## Preconditions

- Shell preamble, typed once: `T=http://localhost:5762; A=http://localhost:3600; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')`.
- Conversation K, with no turn: `curl -s -X POST "${H[@]}" $A/conversations -d '{"origin":{"path":"/playbooks","label":"Playbooks"}}'` → 201, note `id` as K.
- Each browser step is one `browser_evaluate` with the snippet below, changing only what the step names. `SEL` is the element the events are sent to; `FILES` the files carried; `EVENTS` the events sent, in order.

```js
async () => {
  const el = document.querySelector(SEL);
  const dt = new DataTransfer();
  for (const [name, type] of FILES) dt.items.add(new File(['VALDROP'], name, { type }));
  const cancelled = {};
  for (const type of EVENTS) cancelled[type] = !el.dispatchEvent(new DragEvent(type, { bubbles: true, cancelable: true, dataTransfer: dt }));
  await new Promise(r => setTimeout(r, 1500));
  const text = document.body.innerText;
  return { cancelled, message: text.includes('Drop files here') && text.includes('to add them to this conversation'),
    chips: [...document.querySelectorAll('[data-slot="document-chip-name"]')].map(e => e.textContent),
    refused: [...document.querySelectorAll('[data-slot="composer-refusal"]')].map(e => e.textContent), path: location.pathname };
}
```

- The paste snippet (steps 7 and 8), `ITEM` being what the clipboard carries:

```js
async () => {
  const box = document.querySelector('textarea[aria-label="Message to the Assistant"]');
  const dt = new DataTransfer();
  ITEM(dt);
  const before = box.value;
  const cancelled = !box.dispatchEvent(new ClipboardEvent('paste', { bubbles: true, cancelable: true, clipboardData: dt }));
  await new Promise(r => setTimeout(r, 1500));
  const now = new Date(), two = n => String(n).padStart(2, '0');
  return { cancelled, same: box.value === before, now: two(now.getHours()) + '.' + two(now.getMinutes()),
    chips: [...document.querySelectorAll('[data-slot="document-chip-name"]')].map(e => e.textContent) };
}
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5774/conversations/K` and wait for the composer. Snippet with `SEL='[data-slot="split-conversation-body"]'`, `FILES=[['VALDROP a.txt','text/plain']]`, `EVENTS=['dragenter','dragover']` | `message` is `true`; `cancelled.dragover` is `true`; `chips` is empty |
| 2 | Same `SEL` and `FILES`, `EVENTS=['dragleave']` | `message` is `false`; `chips` is empty |
| 3 | Same `SEL`, `FILES=[['VALDROP a.txt','text/plain'],['VALDROP b.zip','application/zip']]`, `EVENTS=['dragenter','dragover','drop']` | `cancelled.drop` is `true`; `message` is `false`; `chips` is `['VALDROP a.txt']`; `refused` has one entry, `VALDROP b.zip was not attached. Attach takes a PDF, an image or text.`; `path` is `/conversations/K` |
| 4 | The first snippet with the `for … dt.items.add` line replaced by `dt.setData('text/plain', 'VALDROP words');`, same `SEL`, `EVENTS=['dragenter','dragover']` | `message` is `false`; `chips` is still `['VALDROP a.txt']` |
| 5 | Press `Remove VALDROP a.txt` | No chip is left |
| 6 | `curl -s -X POST "${H[@]}" $T/playbook-drafts -d '{"conversationId":"K"}'` (201, note `id` as D). Open `http://localhost:5774/conversations/K?playbook=D`, wait for the panel `Playbook`. Snippet with `SEL='[data-slot="split-conversation-body"]'`, `FILES=[['VALDROP studio.txt','text/plain']]`, `EVENTS=['dragenter','dragover','drop']` | `cancelled.drop` is `true`; `chips` is `['VALDROP studio.txt']`; the panel `Playbook` is still open |
| 7 | Paste snippet with `ITEM = dt => dt.items.add(new File([Uint8Array.from(atob('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=='), c => c.charCodeAt(0))], 'image.png', { type: 'image/png' }))` | `same` is `true`; `chips` holds `VALDROP studio.txt` and one name of the form `Pasted image HH.mm.png` whose `HH.mm` equals `now` or the minute before it; no chip is named `image.png` |
| 8 | Paste snippet with `ITEM = dt => dt.setData('text/plain', 'VALDROP words')` | `cancelled` is `false`; `chips` is the same list as after step 7 |
| 9 | Open `http://localhost:5774` (Start) and wait for the composer. First snippet with `SEL='h1'`, `FILES=[['VALDROP start.txt','text/plain']]`, `EVENTS=['dragenter','dragover']`; then again with `EVENTS=['dragenter','dragover','drop']` | First: `message` is `true`. Second: `cancelled.drop` is `true`, `message` is `false`, `chips` is `['VALDROP start.txt']`, `path` is `/` |
| 10 | Press `Remove VALDROP start.txt` | No chip is left |
| 11 | Offline, in `/home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes`: `env PATH=/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin pnpm --filter @helios/ui exec vitest run src/components/composer src/components/start-composer --reporter=verbose` | Exit code 0, no failed test; among the passed tests there are ones about a drop, a drag with no files, a pasted image and its name, and pasted text |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). K is replaced by the id noted.

```sh
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
curl -s -X POST "${H[@]}" http://localhost:5762/playbook-drafts/delete-by-conversation -d '{"conversationIds":["K"]}'
curl -s -X POST "${H[@]}" http://localhost:3600/conversations/delete -d '{"ids":["K"]}'
```
