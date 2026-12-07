# Validation 02 · Delete a document, a conversation's documents, and the ones never attached

Feature: `conversation-documents` · Epic: `02-conversation-owns-documents` · Ticket: `02-document-delete`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: use only the documents this validation uploads.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- The samples exist: `ls /home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/discharge-policy-2026.pdf /home/andres/Helios/titration/.claude/worktrees/conversation-documents/packages/ui/fixtures/documents/action-list.txt` prints both paths.
- Paste these lines at the start of every shell command of this validation (they only define names; the conversation ids are opaque texts, no conversation is created):

```sh
T=http://localhost:5362
W=/home/andres/Helios/titration/.claude/worktrees/conversation-documents
X=/tmp/cd-e02-t02
O=(-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy")
S=$(cat $X-stamp.txt 2>/dev/null)
up() { curl -s -X POST $T/documents "${O[@]}" -F "file=@$W/packages/ui/fixtures/documents/$1;type=$2" | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])" | tee -a $X-ids.txt > $X-$3.txt; cat $X-$3.txt; }
att() { curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/documents/$(cat $X-$1.txt)/attach "${O[@]}" -H "Content-Type: application/json" -d "{\"conversationId\":\"$S-$2\"}"; }
code() { curl -s -o /dev/null -w '%{http_code}' $T/documents/$(cat $X-$1.txt)$2 "${O[@]}"; }
```

- This validation runs `dotnet test`; the orchestrator runs it alone, not beside another validation that builds the .NET solution.
- Run once: `rm -f $X-*; echo "val-e02-t02-$(date +%s)" > $X-stamp.txt`.
- A command may take up to ten minutes (steps 17 and 18 build and run tests); it has timed out only after that. No step waits for the sweep: its timing is proved by its tests in step 17.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `up action-list.txt text/plain d1` | One line starting with `doc_` |
| 2 | `code d1` | `200` (the stack has one development Organization, so another Organization cannot be sent here; the case across Organizations is covered by the tests the file runs) |
| 3 | `curl -s -w '%{http_code}\n' -X DELETE $T/documents/$(cat $X-d1.txt) "${O[@]}"` | `204` and nothing before it |
| 4 | `curl -s -w ' %{http_code}\n' $T/documents/$(cat $X-d1.txt) "${O[@]}"; curl -s -w ' %{http_code}\n' $T/documents/$(cat $X-d1.txt)/content "${O[@]}"` | Two lines, each ending with ` 404` and containing `"code":"document-not-found"` |
| 5 | `curl -s -w ' %{http_code}\n' -X DELETE $T/documents/$(cat $X-d1.txt) "${O[@]}"` | Ends with ` 404`; the body contains `"code":"document-not-found"` |
| 6 | `curl -s -w ' %{http_code}\n' -X DELETE $T/documents/doc_00000000000000000000000000000000 "${O[@]}"` | Ends with ` 404`; the body contains `"code":"document-not-found"` |
| 7 | `up discharge-policy-2026.pdf application/pdf a1; up action-list.txt text/plain a2; up action-list.txt text/plain b1; up action-list.txt text/plain free` | Four lines, each starting with `doc_` |
| 8 | `att a1 a; att a2 a; att b1 b` | `200` three times |
| 9 | `code a1; echo; code a2` | `200`, then `200` (the stack has one development Organization, so another Organization cannot be sent here; the case across Organizations is covered by the tests the file runs) |
| 10 | `curl -s -w '%{http_code}\n' -X DELETE $T/conversations/$S-a/documents "${O[@]}"` | `204` and nothing before it |
| 11 | `code a1; echo; code a1 /content; echo; code a2; echo; code a2 /content` | `404` four times |
| 12 | `curl -s $T/documents/$(cat $X-a1.txt) "${O[@]}"` | The body contains `"code":"document-not-found"` |
| 13 | `code b1; echo; code free` | `200` twice (the document of another conversation and the one attached to none are untouched) |
| 14 | `curl -s -w '%{http_code}\n' -X DELETE $T/conversations/$S-a/documents "${O[@]}"; curl -s -w '%{http_code}\n' -X DELETE $T/conversations/$S-never/documents "${O[@]}"` | `204` twice, nothing else |
| 15 | `curl -s $T/openapi/v1.json \| python3 -c "import json,sys; p=json.load(sys.stdin)['paths']; d=p['/documents/{id}']['delete']; c=p['/conversations/{conversationId}/documents']['delete']; print(d['operationId'], '204' in d['responses'], '404' in d['responses'], c['operationId'], '204' in c['responses'], '503' in c['responses'])"` | `DeleteDocument True True DeleteConversationDocuments True True` |
| 16 | `cd $W && grep -c 'Documents__UnattachedRetention' services/titration/README.md; grep -c 'DELETE /documents/{id}' services/titration/README.md; grep -c 'DELETE /conversations/{conversationId}/documents' services/titration/README.md` | Three numbers, each `1` or more |
| 17 | `cd $W/services/titration && PRE dotnet test --filter "FullyQualifiedName~UnattachedDocumentSweepTests" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` (an old unattached document goes, a recent one stays, an attached one stays whatever its age, with a fake clock) |
| 18 | `cd $W/services/titration && PRE dotnet test --filter "FullyQualifiedName~Titration.Tests.Documents" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` (these tests cover bytes that cannot be removed, the log lines, and 503 `documents-unavailable` on both delete routes when the store is not available) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the lines of Preconditions pasted first:

```sh
for i in $(cat $X-ids.txt 2>/dev/null); do curl -s -o /dev/null -X DELETE $T/documents/$i "${O[@]}"; done; rm -f $X-*
```
