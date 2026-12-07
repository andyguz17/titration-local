# Validation 02 · A page link opens the page with the passage highlighted

Feature: `conversation-documents` · Epic: `05-cited-passage` · Ticket: `02-page-links`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own conversations and documents.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200, GET http://localhost:3200/health answers 200 and GET http://localhost:5362/health answers 200.

## Preconditions

- The sample files are in `/home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/`: `discharge-policy-2026.pdf` (12 pages; page 4 holds "No more than 15% of discharges may leave with at least one test still pending."), `discharge-policy-2025.pdf` (10 pages; page 3 holds "No more than 18% of discharges may leave with at least one test still pending."), `discharge-policy-2019-scanned.pdf` (9 pages, images only) and `action-list.txt`.
- The browser window is 1440 px wide and has one tab. This validation works only in the conversations it creates and never opens a row of Recent.
- The browser tools cannot choose a file, so each conversation is made from the shell: step 1 writes the helper `/tmp/cd-e05-t02-ask.py`. Each run of it uploads the files it is given to titration, creates a new conversation, sends one message with those documents to the real Assistant, waits for the stream to end (up to 5 minutes), reads the conversation back and prints its id (`cid`), the id of each document (`doc <name> <id>`), the citations of the turn and the addresses of the links to documents in the answer. It notes every conversation in `/tmp/cd-e05-t02-cids.txt` for the Teardown. Type each id literally where a step names it; do not use shell variables.
- "A link to a document" is a link inside the text of an answer whose `href` starts with `/documents/`. "The link of the part" is the first one, in the order of the page, that the step describes.
- What the Assistant says is its own judgement. Wording of answers is never checked, and neither is which sentence of the page it cited.
- One retry per part: when the helper's output, or the page, has no link the part can use (the Assistant answered without reading the document, asked a question instead, or wrote no link with a citation), run the part's helper command once more, which makes a new conversation with new uploads, and redo the part from there. No more than one retry per part.
- Step 21 runs in `/home/andres/Helios/titration/.claude/worktrees/conversation-documents`.

## Commands

C0, the helper:

```sh
cat > /tmp/cd-e05-t02-ask.py <<'EOF'
import json, re, sys, time, uuid, urllib.request
T = 'http://localhost:5362'
A = 'http://localhost:3200'
H = {'X-Organization-Id': 'northgate-health', 'X-User-Id': 'andy', 'X-User-Role': 'editor'}
D = '/home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/'
OUT = '/tmp/cd-e05-t02-'
tag, question, specs = sys.argv[1], sys.argv[2], sys.argv[3:]
def call(url, data=None, headers=None, method='POST', timeout=60):
    return urllib.request.urlopen(urllib.request.Request(url, data=data, headers={**H, **(headers or {})}, method=method), timeout=timeout)
def send(url, body, timeout=60):
    return call(url, json.dumps(body).encode(), {'Content-Type': 'application/json'}, timeout=timeout)
def upload(spec):
    name, media, pages = spec.split(',')
    mark = uuid.uuid4().hex
    body = ('--%s\r\nContent-Disposition: form-data; name="file"; filename="%s"\r\nContent-Type: %s\r\n\r\n' % (mark, name, media)).encode() + open(D + name, 'rb').read() + b'\r\n'
    if pages != '-':
        body += ('--%s\r\nContent-Disposition: form-data; name="pages"\r\n\r\n%s\r\n' % (mark, pages)).encode()
    body += ('--%s--\r\n' % mark).encode()
    return name, json.load(call(T + '/documents', body, {'Content-Type': 'multipart/form-data; boundary=' + mark}))['id']
docs = dict(upload(spec) for spec in specs)
cid = json.load(send(A + '/conversations', {'origin': {'path': '/', 'label': 'Conversation'}}))['id']
open(OUT + 'cids.txt', 'a').write(cid + '\n')
print('cid', cid)
for name, did in docs.items():
    print('doc', name, did)
page = {'path': '/conversations/' + cid, 'label': 'Conversation', 'kind': 'conversation'}
turn = {'text': question, 'context': {'page': page}}
if docs:
    turn['documents'] = list(docs.values())
stream = send(A + '/conversations/' + cid + '/turns', turn, timeout=300)
events, sent, start = [], [], time.monotonic()
for raw in stream:
    line = raw.decode().rstrip('\r\n')
    if line.startswith('event: '):
        events.append(line[7:])
    elif line.startswith('data: ') and events[-1:] == ['sources']:
        sent.append(json.loads(line[6:]).get('citations'))
    if time.monotonic() - start > 300:
        break
stored = json.load(call(A + '/conversations/' + cid, method='GET'))['turns'][-1]
sources = stored['sources'] or {}
cites = sources.get('citations') or []
ids = [c['id'] for c in cites]
names = {did: name for name, did in docs.items()}
links = re.findall(r'\[[^\]]+\]\((/documents/[^)\s]+)\)', stored['answer'])
print('events first', events[0], '| last', events[-1], '| error', 'error' in events)
print('status', stored['status'], '| citations key', 'citations' in sources, '| citations', len(cites), '| ids unique', len(set(ids)) == len(ids), '| ids c<number>', all(re.fullmatch(r'c\d+', i) for i in ids), '| same as event', (sent[-1] if sent else None) == sources.get('citations'))
for c in cites:
    print('citation', c['id'], '| doc', names.get(c['documentId'], 'not of this turn'), '| page', c['page'], '| quote length', len(c['quote']))
print('links to documents', links)
json.dump({'cid': cid, 'docs': docs, 'citations': [{k: c[k] for k in ('id', 'documentId', 'page')} for c in cites], 'links': links}, open(OUT + tag + '.json', 'w'))
EOF
rm -f /tmp/cd-e05-t02-cids.txt; echo written
```

C1, one PDF:

```sh
python3 /tmp/cd-e05-t02-ask.py a "According to this policy, what is the target for tests pending at discharge? Say the page." discharge-policy-2026.pdf,application/pdf,12
```

C2, two PDFs:

```sh
python3 /tmp/cd-e05-t02-ask.py b "What changed in the target for tests pending at discharge between these two policies? Say the document and the page for each." discharge-policy-2026.pdf,application/pdf,12 discharge-policy-2025.pdf,application/pdf,10
```

C3, a text file:

```sh
python3 /tmp/cd-e05-t02-ask.py c "Who follows up pending results, according to this list?" action-list.txt,text/plain,-
```

C4, a scanned PDF:

```sh
python3 /tmp/cd-e05-t02-ask.py d "What target does this policy set for tests pending at discharge? Say the page." discharge-policy-2019-scanned.pdf,application/pdf,9
```

C5, the web's tests of the links to a document:

```sh
env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web exec vitest run -t 'opens a document address on the right|navigates any other in-product address|ignores a document that is not of this conversation|passes the citation of the turn as the passage|passes the quote alone for a text document|marks the open citation link as active|shows the scan line|a missing citation highlights nothing|second link moves the open document' 2>&1 | grep -E 'Tests +' | tail -1
```

E1, the links to documents of the page (one `browser_evaluate`):

```js
() => [...document.querySelectorAll('a[href^="/documents/"]')].map((a) => ({ href: a.getAttribute('href'), text: a.textContent, target: a.getAttribute('target') }))
```

E2, what is open on the right (one `browser_evaluate`; it waits by itself, up to 30 s, for the page counter when the address has a `page` and for the highlight or the scan line when the address has a `cite`):

```js
async () => {
  const scan = 'This page is a scan, so the passage cannot be highlighted.';
  const read = () => {
    const p = new URLSearchParams(location.search);
    const text = document.body.innerText;
    return {
      path: location.pathname,
      document: p.get('document'),
      page: p.get('page'),
      cite: p.get('cite'),
      sameDocument: window.__sameDocument === true,
      pageOf: (text.match(/Page \d+ of \d+/) || [null])[0],
      highlighted: [...document.querySelectorAll('mark')].map((m) => m.textContent).join(' ').replace(/\s+/g, ' ').trim(),
      scanLine: text.includes(scan),
      openChips: [...document.querySelectorAll('[data-slot="document-chip"][data-open]')].map((c) => c.textContent),
    };
  };
  const start = Date.now();
  let now = read();
  while (Date.now() - start < 30000) {
    const counted = now.page === null || now.pageOf !== null;
    const cited = now.cite === null || now.highlighted !== '' || now.scanLine;
    if (now.document !== null && counted && cited) break;
    await new Promise((done) => setTimeout(done, 250));
    now = read();
  }
  return now;
}
```

## Steps

Part A · one PDF, the page and the passage, and a reload

| # | Do | Expect |
|---|---|---|
| 1 | Run C0 | `written` |
| 2 | Run C1 | `events first turn \| last done \| error False`; `status answered`. Note the `cid` as CID-A and the id of `doc discharge-policy-2026.pdf` as DOC-A. At least one `citation` line reads `doc discharge-policy-2026.pdf \| page 4`. `links to documents` holds at least one address that starts with `/documents/DOC-A` and has `page=4` and `cite=` |
| 3 | Open `http://localhost:5374/conversations/CID-A`, wait until the question shows in the thread (up to 30 s), run E1 | At least one entry whose `href` starts with `/documents/DOC-A` and holds `page=4` and `cite=`; the first such entry is the link of the part: note its `href` and the value of its `cite`. No entry has `target` `_blank`. The address has no `document` parameter and no text "Page 4 of 12" is on the page |
| 4 | Run in the page `window.__sameDocument = true`, click the link of the part, then run E2 | `path` is `/conversations/CID-A`; `document` is DOC-A; `page` is `4`; `cite` is the value noted in step 3; `sameDocument` is `true` (the product was not loaded again); `pageOf` is `Page 4 of 12`; `openChips` has exactly one entry and it holds `discharge-policy-2026.pdf`; `highlighted` is not empty (it normally holds "15%"; another sentence of page 4 still passes); `scanLine` is `false`. The browser still has one tab. Note `highlighted` |
| 5 | Press "Close" in the head of the panel on the right, then read the address | The address is `http://localhost:5374/conversations/CID-A` with no `document`, `page` or `cite` parameter, and the text "Page 4 of 12" is gone |
| 6 | Reload the page, wait until the question shows in the thread (up to 30 s), click the link with the `href` noted in step 3, then run E2 | `path` is `/conversations/CID-A`; `document` is DOC-A; `page` is `4`; `cite` as noted; `pageOf` is `Page 4 of 12`; `highlighted` equals the text noted in step 4 |

Part B · two documents

| # | Do | Expect |
|---|---|---|
| 7 | Run C2 | `last done`, `error False`, `status answered`. Note the `cid` as CID-B and the id of `doc discharge-policy-2025.pdf` as DOC-B. At least one `citation` line reads `doc discharge-policy-2025.pdf \| page 3`. `links to documents` holds at least one address that starts with `/documents/DOC-B` and has `page=3` and `cite=` |
| 8 | Open `http://localhost:5374/conversations/CID-B`, wait until the question shows (up to 30 s), run E1 | At least one entry whose `href` starts with `/documents/DOC-B` and holds `page=3` and `cite=`; the first is the link of the part. Its `text` is not empty |
| 9 | Click the link of the part, then run E2 | `path` is `/conversations/CID-B`; `document` is DOC-B; `page` is `3`; `pageOf` is `Page 3 of 10`; `highlighted` is not empty (it normally holds "18%"; another sentence of page 3 still passes); `scanLine` is `false`; `openChips` has exactly one entry and it holds `discharge-policy-2025.pdf` (the 2025 chip is the one marked) |
| 10 | Only if E1 in step 8 listed an entry whose `href` starts with `/documents/` followed by the id of `doc discharge-policy-2026.pdf` and holds `page=`: click the first such link, then run E2 | `path` is `/conversations/CID-B`; `document` is that id; `pageOf` ends with `of 12` (if it still ends with `of 10`, the first document was still on screen: run E2 once more and judge that). Without such an entry this step counts as matched |

Part C · a text file

| # | Do | Expect |
|---|---|---|
| 11 | Run C3 | `last done`, `error False`, `status answered`. Note the `cid` as CID-C and the id of `doc action-list.txt` as DOC-C. At least one `citation` line reads `doc action-list.txt \| page None`. `links to documents` holds at least one address that starts with `/documents/DOC-C` and has `cite=` |
| 12 | Open `http://localhost:5374/conversations/CID-C`, wait until the question shows (up to 30 s), run E1 | At least one entry whose `href` starts with `/documents/DOC-C` and holds `cite=`; the first is the link of the part |
| 13 | Click the link of the part, then run E2 | `path` is `/conversations/CID-C`; `document` is DOC-C; `cite` is the link's; `pageOf` is `null` (a text has no page controls); `highlighted` is not empty; `scanLine` is `false`. If the link had no `page=`, `page` is `null` |
| 14 | Read the panel on the right | It shows the text of the file (it holds words of `highlighted`), and there is no "Previous page" or "Next page" control |

Part D · a scanned PDF

| # | Do | Expect |
|---|---|---|
| 15 | Run C4 | `error False`; the last event is `done` or `paused`. Note the `cid` as CID-D and the id of the `doc` line as DOC-D. Read `links to documents` |
| 16 | Open `http://localhost:5374/conversations/CID-D`, wait until the question shows (up to 30 s), run E1 | The page shows the question. If no entry has an `href` that starts with `/documents/DOC-D`, steps 17 and 18 count as matched: go to step 19 (the scan line is then judged by step 21 alone). Otherwise the first such entry is the link of the part: note whether its `href` holds `cite=` and the value of its `page=` |
| 17 | Only with a link of the part: click it, then run E2 | `path` is `/conversations/CID-D`; `document` is DOC-D; `highlighted` is empty; when the link had `page=`, `page` is that value and `pageOf` starts with `Page ` followed by it |
| 18 | Only with a link of the part that holds `cite=`: read `scanLine` of step 17 | `true`: the line "This page is a scan, so the passage cannot be highlighted." shows under the head. For a link without `cite=` this step counts as matched |

Part E · the address alone, and the named tests

| # | Do | Expect |
|---|---|---|
| 19 | Open `http://localhost:5374/conversations/CID-A?document=DOC-A&page=4&cite=` followed by the `cite` value noted in step 3, then run E2 | `document` is DOC-A; `pageOf` is `Page 4 of 12`; `highlighted` equals the text noted in step 4 |
| 20 | Open `http://localhost:5374/conversations/CID-A?document=DOC-A&page=4&cite=c999`, then run E2 (it waits its 30 s) | `document` is DOC-A; `pageOf` is `Page 4 of 12`; `highlighted` is empty; `scanLine` is `false` |
| 21 | Run C5 | One line with `passed` and a count of 9 or more, and no `failed` |

In the tables `\|` stands for the character `|` of the printed line, and CID-A, DOC-A and the like stand for the ids noted.

## Pass

Every step's "Expect" matched (a part redone on its one allowed retry is judged on the second run; steps 10, 17 and 18 count only when their condition holds).

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. These are failures: a click on a link to a document that changes the path away from `/conversations/<id>`, loads the product again or opens a new tab; the document open on another page than the link's; in step 9 no chip marked, two marked, or the 2026 chip marked; no highlighted text after a click on a link that carries the `cite` of a citation of a page with text (steps 4, 6, 9, 13); a highlight or the scan line for `cite=c999` in step 20; a part with no usable link in its first run and again in its retry (parts A, B and C). In part D no link is not a failure. The wording of an answer, the text of a link, which sentence of the page is highlighted, and links without `page` or `cite` beside the one used are never a reason to fail.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Close the panel if it is open. Deleting a conversation removes its documents.

```sh
python3 - <<'EOF'
import json, urllib.error, urllib.request
H = {'Content-Type': 'application/json', 'X-Organization-Id': 'northgate-health', 'X-User-Id': 'andy', 'X-User-Role': 'editor'}
for cid in sorted(set(open('/tmp/cd-e05-t02-cids.txt').read().split())):
    try:
        print(cid, urllib.request.urlopen(urllib.request.Request('http://localhost:3200/conversations/delete', data=json.dumps({'ids': [cid]}).encode(), headers=H, method='POST'), timeout=60).status)
    except urllib.error.HTTPError as error:
        print(cid, error.code)
EOF
```

Each line ends with `204`.
