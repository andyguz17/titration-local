# Validation 04 · A turn attaches its documents and keeps their details

Feature: `conversation-documents` · Epic: `02-conversation-owns-documents` · Ticket: `04-turn-document-details`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own conversations and documents.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3200/health` both print `200`.

## Preconditions

- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- The samples exist: `ls /home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/discharge-policy-2026.pdf /home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/action-list.txt` prints both paths.
- Paste these lines at the start of every shell command of this validation (they only define names; ids are kept in files under `/tmp`):

```sh
T=http://localhost:5362
A=http://localhost:3200
W=/home/andres/Helios/titration/.claude/worktrees/conversation-documents
X=/tmp/cd-e02-t04
H=(-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor")
J=(-H "Content-Type: application/json")
mk() { curl -s -X POST $A/conversations "${H[@]}" "${J[@]}" -d '{"origin":{"path":"/","label":"Conversation"}}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])" | tee -a $X-cids.txt > $X-$1.txt; cat $X-$1.txt; }
up() { curl -s -X POST $T/documents "${H[@]}" -F "file=@$W/packages/ui/fixtures/documents/$1;type=$2" "${@:4}" | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])" | tee -a $X-ids.txt > $X-$3.txt; cat $X-$3.txt; }
body() { python3 -c "import json,sys; c,q,docs=sys.argv[1],sys.argv[2],sys.argv[3:]; b={'text':q,'context':{'page':{'path':'/conversations/'+c,'label':'Conversation','kind':'conversation'}}}; b.update({'documents':docs} if docs else {}); print(json.dumps(b))" "$@"; }
turn() { c=$(cat $X-$1.txt); curl -sN --max-time 300 -o $X-$2.txt -X POST $A/conversations/$c/turns "${H[@]}" "${J[@]}" -d "$(body $c "$3" "${@:4}")"; grep '^event: ' $X-$2.txt | uniq -c; }
refused() { c=$(cat $X-$1.txt); curl -s --max-time 60 -w ' %{http_code}\n' -X POST $A/conversations/$c/turns "${H[@]}" "${J[@]}" -d "$(body $c "$2" "${@:3}")"; }
conv() { curl -s $A/conversations/$(cat $X-$1.txt) "${H[@]}" | python3 -c "import json,sys; t=json.load(sys.stdin)['turns']; print($2)"; }
```

- Run once: `rm -f $X-*`.
- Steps that read a stream allow up to 5 minutes (`--max-time 300`); `curl` writes the stream to a file under `/tmp` and the same command prints its event names. Judge only what the step lists, never what the Assistant wrote. A turn that ends with `event: paused` is as good as one that ends with `event: done`.
- Other commands may take up to ten minutes (steps 14 to 16 run tests); they have timed out only after that.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `mk c1; mk c2` | Two lines, each one conversation id |
| 2 | `up discharge-policy-2026.pdf application/pdf d1 -F pages=12; up action-list.txt text/plain d2` | Two lines, each starting with `doc_` |
| 3 | `turn c1 s1 "What is this document about? Answer in one sentence." $(cat $X-d1.txt)` | The first line printed is `event: turn` (count 1); no line reads `event: error`; the last line is `event: done` or `event: paused` |
| 4 | `grep -A1 '^event: turn' $X-s1.txt \| grep '^data: ' \| head -1 \| cut -c7- \| python3 -c "import json,sys; d=json.load(sys.stdin)['documents']; print(len(d), d[0]['id']=='$(cat $X-d1.txt)', d[0]['name'])"` | `1 True discharge-policy-2026.pdf` |
| 5 | `conv c1 "(len(t), len(t[0]['documents']), sorted(t[0]['documents'][0]))"` | `(1, 1, ['id', 'mediaType', 'name', 'pages', 'sizeBytes'])` |
| 6 | `conv c1 "(t[0]['documents'][0]['id']=='$(cat $X-d1.txt)', t[0]['documents'][0]['name'], t[0]['documents'][0]['mediaType'], t[0]['documents'][0]['pages'], t[0]['documents'][0]['sizeBytes']==$(stat -c %s $W/packages/ui/fixtures/documents/discharge-policy-2026.pdf))"` | `(True, 'discharge-policy-2026.pdf', 'application/pdf', 12, True)` |
| 7 | `curl -s $T/documents/$(cat $X-d1.txt) "${H[@]}" \| python3 -c "import json,sys; print(json.load(sys.stdin)['conversationId']=='$(cat $X-c1.txt)')"` | `True` |
| 8 | `refused c2 "What is this document about?" $(cat $X-d1.txt); conv c2 "len(t)"` | A line ending with ` 409` whose body contains `"code":"document-in-another-conversation"`, then `0` |
| 9 | `refused c2 "What is this document about?" doc_00000000000000000000000000000000; conv c2 "len(t)"` | A line ending with ` 404` whose body contains `"code":"document-not-found"`, then `0` |
| 10 | `refused c2 "What do these two documents say?" $(cat $X-d2.txt) $(cat $X-d1.txt); conv c2 "len(t)"` | A line ending with ` 409` whose body contains `"code":"document-in-another-conversation"`, then `0` |
| 11 | `turn c1 s2 "Which year does that policy apply to? Answer in one sentence." $(cat $X-d1.txt); conv c1 "(len(t), [x['id']=='$(cat $X-d1.txt)' for x in t[1]['documents']], t[1]['documents'][0]['pages'], len(t[0]['documents']))"` | The events start with `event: turn`, hold no `event: error` and end with `event: done` or `event: paused`; then `(2, [True], 12, 1)` |
| 12 | `turn c2 s3 "Hello. Answer with one short sentence."; conv c2 "(len(t), t[0]['documents'])"` | The events start with `event: turn`, hold no `event: error` and end with `event: done` or `event: paused`; then `(1, [])` |
| 13 | `conv c1 "[s.get('documentId')=='$(cat $X-d1.txt)' for x in t for s in x['steps'] if s.get('name')=='delegate_document_reader']"` | A list in which every entry is `True`. An empty list `[]` also passes (the Assistant chose not to read the document; step 14 proves the rule by its named test) |
| 14 | `cd $W && PRE pnpm --filter @titration/assistant exec vitest run src/conversation/infrastructure/system-prompt.spec.ts src/conversation/infrastructure/document-reader-tool.spec.ts src/conversation/infrastructure/strands-event-mapper.spec.ts src/conversation/send-turn/send-turn.handler.spec.ts --reporter=verbose 2>&1 \| grep -cE '✓.*(lists the other documents of the Conversation on a line that starts with Other documents of this conversation\|reads a document of an earlier turn of the Conversation\|refuses an id that is not one of the documents of the Conversation\|carries the id of the document a delegate_document_reader call read as documentId\|rejects a turn with documents when Titration does not answer\|rejects a turn with documents when no Titration address is configured)'` | `6` |
| 15 | `cd $W && PRE pnpm --filter @titration/assistant exec vitest run src/conversation/send-turn src/conversation/infrastructure/titration-document-library.spec.ts src/conversation/infrastructure/postgres-conversation-store.spec.ts src/conversation/infrastructure/turn-system-prompt.spec.ts 2>&1 \| grep -E 'Tests +' \| tail -1` | One line with `passed` and a count of 1 or more, and no `failed` (these specs cover the attach step, both rejections, Titration not answering and the stored shape) |
| 16 | `cd $W && PRE pnpm --filter @titration/web check > $X-web.txt 2>&1 && echo CHECK-OK; grep -c "error TS" $X-web.txt; PRE pnpm --filter @titration/web exec vitest run src/shell/AssistantTurnDocuments.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | `CHECK-OK`, then `0`, then one line with `passed` and no `failed` |
| 17 | `cd $W && grep -c "document-in-another-conversation" docs/decisions/0018-assistant-contract.md; grep -c "document-in-another-conversation" services/assistant/README.md; grep -c "documentId" docs/decisions/0018-assistant-contract.md; grep -c "documentId" services/assistant/README.md; grep -c "documentId" apps/web/src/services/assistant/assistant.contract.ts` | Five numbers, each `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. A stream that ends with `event: error`, or a 4xx or 5xx answer where a stream is expected, is a failure. What the Assistant wrote in its answers is never a reason to fail.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the lines of Preconditions pasted first:

```sh
curl -s -o /dev/null -X POST $A/conversations/delete "${H[@]}" "${J[@]}" -d "$(python3 -c "import json; print(json.dumps({'ids':open('$X-cids.txt').read().split()}))")"; for i in $(cat $X-ids.txt 2>/dev/null); do curl -s -o /dev/null -X DELETE $T/documents/$i "${H[@]}"; done; rm -f $X-*
```
