# Validation 03 · Suggestions in a turn

Feature: `conversation-page` · Epic: `02-assistant-in-a-conversation` · Ticket: `03-suggestions-in-a-turn`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own conversations.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

## Preconditions

- No data is needed beforehand: the steps create four conversations of their own (three with C2, one inside C9).
- `CID1`, `CID2` and `CID3` are ids the steps tell you to note. Type each id literally in place of its name in the commands; do not use shell variables.
- Steps that read a stream allow up to 5 minutes (`--max-time 300`); `curl` writes the stream to a file under `/tmp`. Whether the Assistant suggests anything is its own judgement, and so is what it writes: judge only the structure each step lists.
- Step 1 writes the helper `/tmp/cp-e02-t03-check.py`, which reads a stream file, prints its structure and keeps the texts of its `suggestions` event (or `[]`) in `<stream file>.json` for the next command.
- Step 11 runs in `/home/andres/Helios/titration/.claude/worktrees/conversation-page`.

## Commands

C0, the helper:

```sh
cat > /tmp/cp-e02-t03-check.py <<'EOF'
import json, re, sys
path = sys.argv[1]
s = open(path).read().replace('\r', '')
ev = re.findall(r'^event: (.+)$', s, re.M)
sg = [json.loads(x)['suggestions'] for x in re.findall(r'^event: suggestions\ndata: (.*)$', s, re.M)]
texts = [i for i, e in enumerate(ev) if e == 'text'] or [-1]
placed = (not sg) or (max(texts) < ev.index('suggestions') < len(ev) - 1)
print('first', ev[0], '| last', ev[-1], '| error', 'error' in ev, '| suggestions events', len(sg), '| lengths', [len(t) for e in sg for t in e], '| strings', all(isinstance(t, str) for e in sg for t in e), '| placed', placed)
json.dump(sg[0] if sg else [], open(path + '.json', 'w'))
EOF
echo written
```

C1, the tool:

```sh
curl -s http://localhost:3300/capabilities | python3 -c "import json,sys; print([(t['name'],t['source'],t['readOnly']) for t in json.load(sys.stdin)['tools'] if t['name']=='suggest_next'])"
```

C2, create a conversation:

```sh
curl -s -w '\n%{http_code}\n' -X POST http://localhost:3300/conversations -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"origin":{"path":"/","label":"Conversation"}}'
```

C3, a question:

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t03-a.txt -X POST http://localhost:3300/conversations/CID1/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"How many patients do we have?","context":{"page":{"path":"/conversations/CID1","label":"Conversation","kind":"conversation"}}}'; python3 /tmp/cp-e02-t03-check.py /tmp/cp-e02-t03-a.txt
```

C4, its stored turn:

```sh
curl -s http://localhost:3300/conversations/CID1 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; t=json.load(sys.stdin)['turns'][-1]; e=json.load(open('/tmp/cp-e02-t03-a.txt.json')); print(t['status'], '| list', isinstance(t['suggestions'], list), '| same as event', t['suggestions']==e)"
```

C5, a question that asks for what to ask next:

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t03-b.txt -X POST http://localhost:3300/conversations/CID2/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"How many patients do we have? Also suggest what I could ask next.","context":{"page":{"path":"/conversations/CID2","label":"Conversation","kind":"conversation"}}}'; python3 /tmp/cp-e02-t03-check.py /tmp/cp-e02-t03-b.txt
```

C6, its stored turn:

```sh
curl -s http://localhost:3300/conversations/CID2 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; t=json.load(sys.stdin)['turns'][-1]; e=json.load(open('/tmp/cp-e02-t03-b.txt.json')); print(t['status'], '| count', len(t['suggestions']), '| same as event', t['suggestions']==e)"
```

C7, a request that the Assistant may answer with a Plan or a question:

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t03-c.txt -X POST http://localhost:3300/conversations/CID3/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"Create a new analysis called Validation 0203 that counts patients by month.","context":{"page":{"path":"/conversations/CID3","label":"Conversation","kind":"conversation"}}}'; python3 /tmp/cp-e02-t03-check.py /tmp/cp-e02-t03-c.txt
```

C8, its stored turn:

```sh
curl -s http://localhost:3300/conversations/CID3 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; t=json.load(sys.stdin)['turns'][-1]; e=json.load(open('/tmp/cp-e02-t03-c.txt.json')); print(t['status'], '| stored', len(t['suggestions']), '| same as event', t['suggestions']==e)"
```

C9, a turn stopped as soon as it starts (it creates its own conversation, sends a turn, sends Stop when the `turn` event arrives, and reads the stored turn; `curl` alone cannot stop a stream it is reading):

```sh
python3 - <<'EOF'
import json, urllib.error, urllib.request
B = 'http://localhost:3300'
H = {'Content-Type': 'application/json', 'X-Organization-Id': 'northgate-health', 'X-User-Id': 'andy', 'X-User-Role': 'editor'}
def post(path, body):
    return urllib.request.urlopen(urllib.request.Request(B + path, data=json.dumps(body).encode(), headers=H, method='POST'), timeout=300)
cid = json.load(post('/conversations', {'origin': {'path': '/', 'label': 'Conversation'}}))['id']
page = {'path': '/conversations/' + cid, 'label': 'Conversation', 'kind': 'conversation'}
stream = post('/conversations/' + cid + '/turns', {'text': 'Describe every kind of data we receive, source by source, in as much detail as you can.', 'context': {'page': page}})
events, stop = [], None
for raw in stream:
    line = raw.decode().strip()
    if line.startswith('event: '):
        events.append(line[7:])
    elif line.startswith('data: ') and events[-1:] == ['turn'] and stop is None:
        turn_id = json.loads(line[6:])['id']
        try:
            stop = post('/conversations/' + cid + '/turns/' + turn_id + '/stop', {}).status
        except urllib.error.HTTPError as error:
            stop = error.code
turn = json.load(urllib.request.urlopen(urllib.request.Request(B + '/conversations/' + cid, headers=H), timeout=60))['turns'][-1]
print('stop', stop, '| suggestions event', 'suggestions' in events, '| last', events[-1], '| status', turn['status'], '| stored', turn['suggestions'])
EOF
```

C10, the service's tests of the tool's limits, the paused turn and the turn log:

```sh
env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/assistant exec vitest run src/conversation 2>&1 | grep -E 'Tests +' | tail -1
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run C0 | `written` |
| 2 | Run C1 | `[('suggest_next', 'local', True)]` |
| 3 | Run C2 three times; note the ids as `CID1`, `CID2`, `CID3` | Each run ends with `201` and its body has an `id` |
| 4 | Run C3 | `first turn`; `last done` or `last paused`; `error False`; `suggestions events` is `0` or `1`; `lengths` has at most three numbers, each from 1 to 80; `strings True`; `placed True`. With `last paused`, `suggestions events` must be `0` |
| 5 | Run C4 | `list True` and `same as event True`; the status is `answered` when step 4 printed `last done`, `waiting` when it printed `last paused` |
| 6 | Run C5 | `first turn`; `last done`; `error False`; `suggestions events 1`; `lengths` has one to three numbers, each from 1 to 80; `strings True`; `placed True` |
| 7 | Run C6 | `answered`; `count` equal to the number of entries of `lengths` in step 6; `same as event True` |
| 8 | Run C7 | `first turn`; `error False`; then one of two: `last paused` with `suggestions events 0`, or `last done` with `suggestions events` `0` or `1`, at most three `lengths` from 1 to 80 and `placed True` |
| 9 | Run C8 | `same as event True`; with `last paused` in step 8 the line starts with `waiting` and has `stored 0` |
| 10 | Run C9. If it prints `stop 409` (the turn ended before Stop reached it), run it once more and judge the second run | `stop 202 \| suggestions event False \| last done \| status stopped \| stored []` |
| 11 | Run C10 | One line with `passed` and a count of 1 or more, and no `failed` |

In the table `\|` stands for the character `|` of the printed line.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. These are failures: more than one `suggestions` event in a stream; more than three texts; a text longer than 80 characters or empty; a `suggestions` event in a stream that ends with `paused` or in a stopped turn; a stored turn without the field `suggestions` (the command ends with `KeyError`); stored texts that differ from the event's; no `suggestions` event in step 6. No suggestions in steps 4 and 8 is not a failure. The wording of an answer or of a suggestion is never a reason to fail.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (conversations cannot be deleted yet; the four created here stay on the slot's volume. The Plan of step 8, if one was proposed, is never approved, so no analysis is created)
```
