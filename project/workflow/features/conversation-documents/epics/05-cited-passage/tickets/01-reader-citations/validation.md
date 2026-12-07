# Validation 01 · The reader's citations

Feature: `conversation-documents` · Epic: `05-cited-passage` · Ticket: `01-reader-citations`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own conversations and documents.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:3200/health` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` each print `200`.

## Preconditions

- The sample files are in `/home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/`: `discharge-policy-2026.pdf` (12 pages; page 4 holds "No more than 15% of discharges may leave with at least one test still pending."), `discharge-policy-2025.pdf` (10 pages; page 3 holds "No more than 18% of discharges may leave with at least one test still pending.") and `action-list.txt`.
- No data is needed beforehand. Step 1 writes the helper `/tmp/cd-e05-t01-ask.py`. Each run of it uploads the files it is given to titration, creates a new conversation, sends one message with those documents to the real Assistant, waits for the stream to end (up to 5 minutes), reads the conversation back and prints what the steps judge. It notes every conversation it creates in `/tmp/cd-e05-t01-cids.txt` for the Teardown.
- What the Assistant says is its own judgement: judge only the lines each step lists (event names, the stored status, the citations of the turn and the addresses of the Markdown links in the answer), never a sentence. The helper never prints a quote, only its length.
- One retry: when a run of C1, C2 or C3 ends without the citation or the link its step expects (the Assistant answered without reading the document, asked a question instead, or did not link), run the same command once more, which uses a new conversation and new uploads, and judge the second run. No more than one retry per step.
- Step 6 runs in `/home/andres/Helios/titration/.claude/worktrees/conversation-documents`.

## Commands

C0, the helper:

```sh
cat > /tmp/cd-e05-t01-ask.py <<'EOF'
import json, re, sys, time, uuid, urllib.request
T = 'http://localhost:5362'
A = 'http://localhost:3200'
H = {'X-Organization-Id': 'northgate-health', 'X-User-Id': 'andy', 'X-User-Role': 'editor'}
D = '/home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/'
OUT = '/tmp/cd-e05-t01-'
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
rm -f /tmp/cd-e05-t01-cids.txt; echo written
```

C1, one PDF:

```sh
python3 /tmp/cd-e05-t01-ask.py a "What is the target for tests pending at discharge in this policy? Say the page." discharge-policy-2026.pdf,application/pdf,12
```

C2, two PDFs:

```sh
python3 /tmp/cd-e05-t01-ask.py b "How does the target for tests pending at discharge differ between these two policies? Say the document and the page for each." discharge-policy-2026.pdf,application/pdf,12 discharge-policy-2025.pdf,application/pdf,10
```

C3, a text file:

```sh
python3 /tmp/cd-e05-t01-ask.py c "According to this list, who follows up pending results?" action-list.txt,text/plain,-
```

C4, a message with no document:

```sh
python3 /tmp/cd-e05-t01-ask.py d "How many patients do we have?"
```

C5, the service's tests of the citations:

```sh
env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/assistant exec vitest run src/conversation -t 'citations of a PDF with the page and the quote|citations of a text document with the quote and no page|names each citation with its id in the result|citation ids unique across two reads|citations in the sources event|keeps every citation|no citations key|never logs a quote|link form of a document' 2>&1 | grep -E 'Tests +' | tail -1
```

C6, the records:

```sh
grep -c 'citations' /home/andres/Helios/titration/.claude/worktrees/conversation-documents/docs/decisions/0018-assistant-contract.md /home/andres/Helios/titration/.claude/worktrees/conversation-documents/services/assistant/README.md; grep -c 'cite=' /home/andres/Helios/titration/.claude/worktrees/conversation-documents/docs/decisions/0018-assistant-contract.md
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run C0 | `written` |
| 2 | Run C1 (one retry allowed, see Preconditions) | A line `doc discharge-policy-2026.pdf <id>`: note the id. `events first turn \| last done \| error False`. The status line reads `status answered \| citations key True`, `citations` 1 or more, `ids unique True`, `ids c<number> True`, `same as event True`. At least one `citation` line reads `doc discharge-policy-2026.pdf \| page 4` with `quote length` above 0, and no `citation` line reads `not of this turn`. `links to documents` holds at least one address that starts with `/documents/` followed by the noted id |
| 3 | Run C2 (one retry allowed) | `last done`, `error False`, `status answered`, `ids unique True`, `ids c<number> True`, `same as event True`. At least one `citation` line reads `doc discharge-policy-2026.pdf \| page 4` and at least one reads `doc discharge-policy-2025.pdf \| page 3`, each with `quote length` above 0. `links to documents` holds at least one address that starts with `/documents/` followed by one of the two ids printed on the `doc` lines |
| 4 | Run C3 (one retry allowed) | `last done`, `error False`, `status answered`, `ids unique True`, `same as event True`. At least one `citation` line reads `doc action-list.txt \| page None` with `quote length` above 0. `links to documents` holds at least one address that starts with `/documents/` followed by the id of the `doc` line |
| 5 | Run C4 | No `doc` line. `error False`; the last event is `done` or `paused`. The status line has `citations key False \| citations 0` and `same as event True`; no `citation` line |
| 6 | Run C5 | One line with `passed` and a count of 9 or more, and no `failed` |
| 7 | Run C6 | Three counts; each is 1 or more |

In the table `\|` stands for the character `|` of the printed line.

## Pass

Every step's "Expect" matched (a step judged on its one allowed retry counts as matched).

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. These are failures: a command that ends with a Python error (a rejected upload or turn, a turn without the field `sources`, a citation without `id`, `documentId`, `page` or `quote`); two citations of a turn with the same id; citations in the stored turn that differ from the ones of the `sources` event; a `citations` key on the turn of step 5; no citation of page 4, or no link to the document, in step 2 and again in its retry. A citation of another sentence, more citations than expected, a link without `page` or `cite`, and the wording of an answer are never a reason to fail.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Deleting a conversation removes its documents.

```sh
python3 - <<'EOF'
import json, urllib.error, urllib.request
H = {'Content-Type': 'application/json', 'X-Organization-Id': 'northgate-health', 'X-User-Id': 'andy', 'X-User-Role': 'editor'}
for cid in sorted(set(open('/tmp/cd-e05-t01-cids.txt').read().split())):
    try:
        print(cid, urllib.request.urlopen(urllib.request.Request('http://localhost:3200/conversations/delete', data=json.dumps({'ids': [cid]}).encode(), headers=H, method='POST'), timeout=60).status)
    except urllib.error.HTTPError as error:
        print(cid, error.code)
EOF
```

Each line ends with `204`.
