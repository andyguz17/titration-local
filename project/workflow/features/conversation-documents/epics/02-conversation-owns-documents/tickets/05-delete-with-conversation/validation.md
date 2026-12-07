# Validation 05 · Deleting a conversation removes its documents

Feature: `conversation-documents` · Epic: `02-conversation-owns-documents` · Ticket: `05-delete-with-conversation`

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
X=/tmp/cd-e02-t05
H=(-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor")
J=(-H "Content-Type: application/json")
mk() { curl -s -X POST $A/conversations "${H[@]}" "${J[@]}" -d '{"origin":{"path":"/","label":"Conversation"}}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])" | tee -a $X-cids.txt > $X-$1.txt; cat $X-$1.txt; }
up() { curl -s -X POST $T/documents "${H[@]}" -F "file=@$W/packages/ui/fixtures/documents/$1;type=$2" | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])" | tee -a $X-ids.txt > $X-$3.txt; cat $X-$3.txt; }
att() { curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/documents/$(cat $X-$1.txt)/attach "${H[@]}" "${J[@]}" -d "{\"conversationId\":\"$(cat $X-$2.txt)\"}"; }
code() { curl -s -o /dev/null -w '%{http_code}' $T/documents/$(cat $X-$1.txt)$2 "${H[@]}"; }
del() { curl -s -w ' %{http_code}\n' -X POST $A/conversations/delete "${H[@]}" "${J[@]}" -d "$(python3 -c "import json,sys; print(json.dumps({'ids':sys.argv[1:]}))" "$@")"; }
```

- Run once: `rm -f $X-*`.
- The documents are attached to their conversation straight through Titration's `POST /documents/{id}/attach`, so no step needs the Assistant to answer a message.
- Step 6 is the only step that waits: one command that asks again every 2 seconds for up to 60 seconds. Other commands may take up to ten minutes (steps 11 and 12 run tests).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `mk c1; mk c2; mk c3` | Three lines, each one conversation id |
| 2 | `up discharge-policy-2026.pdf application/pdf d1; up action-list.txt text/plain d2; up action-list.txt text/plain d3` | Three lines, each starting with `doc_` |
| 3 | `att d1 c1; att d2 c1; att d3 c2` | `200` three times |
| 4 | `del $(cat $X-c1.txt) $(cat $X-c3.txt)` | A line that is only ` 204` (no body; `c3` has no documents) |
| 5 | `curl -s -w ' %{http_code}\n' $A/conversations/$(cat $X-c1.txt) "${H[@]}"` | Ends with ` 404`; the body contains `"code":"conversation_not_found"` |
| 6 | `for i in $(seq 1 30); do a=$(code d1); b=$(code d2); [ "$a$b" = 404404 ] && break; sleep 2; done; echo $a $b` | `404 404` |
| 7 | `code d1 /content; echo; code d2 /content; echo; curl -s $T/documents/$(cat $X-d1.txt) "${H[@]}"` | `404`, `404`, then a body that contains `"code":"document-not-found"` |
| 8 | `curl -s $T/documents/$(cat $X-d3.txt) "${H[@]}" \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['conversationId']=='$(cat $X-c2.txt)')"` | `True` (the document of a conversation that was not deleted stays) |
| 9 | `del $(cat $X-c2.txt) no-such-conversation-e02-t05` | Ends with ` 404`; the body contains `"code":"conversation_not_found"` |
| 10 | `curl -s -o /dev/null -w '%{http_code}\n' $A/conversations/$(cat $X-c2.txt) "${H[@]}"; code d3` | `200` then `200` (nothing was deleted) |
| 11 | `cd $W && PRE pnpm --filter @titration/assistant exec vitest run src/conversation --reporter=verbose 2>&1 \| grep -E '✓' \| grep -oE '(records a pending removal of the documents for each deleted Conversation in the same transaction\|records no pending removal when the delete rolls back\|removes the row when Titration answers 204\|keeps the row and warns once when Titration does not answer 204)' \| sort -u \| wc -l` | `4` |
| 12 | `cd $W && PRE pnpm --filter @titration/assistant exec vitest run src/conversation/delete-conversations src/conversation/infrastructure/postgres-conversation-store.spec.ts 2>&1 \| grep -E 'Tests +' \| tail -1` | One line with `passed` and a count of 1 or more, and no `failed` |
| 13 | `cd $W && grep -c "^## Amendment" docs/decisions/0033-conversations-list-rename-delete.md; grep -ci "document" docs/decisions/0033-conversations-list-rename-delete.md; grep -cE "DELETE /conversations/\{conversationId\}/documents" services/assistant/README.md` | Three numbers, each `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the lines of Preconditions pasted first:

```sh
del $(cat $X-c2.txt) > /dev/null; for i in $(cat $X-ids.txt 2>/dev/null); do curl -s -o /dev/null -X DELETE $T/documents/$i "${H[@]}"; done; rm -f $X-*
```
