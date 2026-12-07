# Validation 01 · A document carries its conversation and its pages

Feature: `conversation-documents` · Epic: `02-conversation-owns-documents` · Ticket: `01-document-conversation-link`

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
X=/tmp/cd-e02-t01
O=(-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy")
J=(-H "Content-Type: application/json")
S=$(cat $X-stamp.txt 2>/dev/null)
up() { curl -s -o $X-up.json -w '%{http_code}\n' -X POST $T/documents "${O[@]}" -F "file=@$W/packages/ui/fixtures/documents/$1;type=$2" "${@:3}"; python3 -c "import json; d=json.load(open('$X-up.json')); 'id' in d and open('$X-ids.txt','a').write(d['id']+'\n')"; }
up_field() { python3 -c "import json; d=json.load(open('$X-up.json')); print($1)"; }
att() { curl -s -w ' %{http_code}\n' -X POST $T/documents/$1/attach "${O[@]}" "${J[@]}" -d "$2"; }
get() { curl -s $T/documents/$1 "${O[@]}" | python3 -c "import json,sys; d=json.load(sys.stdin); print($2)"; }
```

- This validation runs `dotnet test`; the orchestrator runs it alone, not beside another validation that builds the .NET solution.
- Run once: `rm -f $X-*; echo "val-e02-t01-$(date +%s)" > $X-stamp.txt`.
- A command may take up to ten minutes (step 20 builds and runs tests); it has timed out only after that.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `up discharge-policy-2026.pdf application/pdf -F pages=12; up_field "d['id']" > $X-d1.txt; up_field "(d['name'], d['mediaType'], d['pages'], d['conversationId'], sorted(d))"` | `201` then `('discharge-policy-2026.pdf', 'application/pdf', 12, None, ['conversationId', 'createdAt', 'createdBy', 'id', 'mediaType', 'name', 'pages', 'sizeBytes'])` |
| 2 | `get $(cat $X-d1.txt) "(d['pages'], d['conversationId'])"` | `(12, None)` |
| 3 | `up discharge-policy-2026.pdf application/pdf; up_field "(d['pages'], d['conversationId'])"` | `201` then `(None, None)` |
| 4 | `up action-list.txt text/plain; up_field "d['id']" > $X-d2.txt; up_field "(d['name'], d['mediaType'], d['pages'], d['conversationId'])"` | `201` then `('action-list.txt', 'text/plain', None, None)` |
| 5 | `up discharge-policy-2026.pdf application/pdf -F pages=601; up_field "(d['code'], d['message'])"` | `400` then `('document-too-many-pages', 'A PDF can be up to 600 pages')` |
| 6 | `up discharge-policy-2026.pdf application/pdf -F pages=600; up_field "d['pages']"` | `201` then `600` |
| 7 | `for p in 0 -3 1.5 abc; do up discharge-policy-2026.pdf application/pdf -F pages=$p; up_field "d['code']"; done` | Four times `400` followed by `validation-failed` |
| 8 | `up action-list.txt text/plain -F pages=3; up_field "d['code']"` | `400` then `validation-failed` |
| 9 | `att $(cat $X-d1.txt) "{\"conversationId\":\"$S-a\"}" \| python3 -c "import sys,json; b,c=sys.stdin.read().rsplit(' ',1); print(c.strip(), json.loads(b)['conversationId']=='$S-a')"` | `200 True` |
| 10 | Repeat step 9 | `200 True` |
| 11 | `att $(cat $X-d1.txt) "{\"conversationId\":\"$S-b\"}"` | Ends with ` 409`; the body contains `"code":"document-in-another-conversation"` |
| 12 | `get $(cat $X-d1.txt) "d['conversationId']=='$S-a'"` | `True` |
| 13 | `echo single-organization-stack` | `single-organization-stack` (the stack has one development Organization, so another Organization cannot be sent here; the 404 across Organizations is covered by the tests of step 20) |
| 14 | `att doc_00000000000000000000000000000000 "{\"conversationId\":\"$S-a\"}"` | Ends with ` 404`; the body contains `"code":"document-not-found"` |
| 15 | `att $(cat $X-d2.txt) '{}'; att $(cat $X-d2.txt) '{"conversationId":""}'; att $(cat $X-d2.txt) "{\"conversationId\":\"$(python3 -c "print('v'*129)")\"}"` | Three lines, each ending with ` 400` and containing `"code":"validation-failed"` |
| 16 | `get $(cat $X-d2.txt) "d['conversationId']"` | `None` |
| 17 | `L=$(python3 -c "print('$S'.ljust(128,'v'))"); att $(cat $X-d2.txt) "{\"conversationId\":\"$L\"}" \| python3 -c "import sys,json; b,c=sys.stdin.read().rsplit(' ',1); print(c.strip(), len(json.loads(b)['conversationId']))"` | `200 128` |
| 18 | `curl -s $T/openapi/v1.json \| python3 -c "import json,sys; d=json.load(sys.stdin); a=d['paths']['/documents/{id}/attach']['post']; f=d['paths']['/documents']['post']['requestBody']['content']['multipart/form-data']['schema']['properties']; s=d['components']['schemas']['Document']['properties']; print(a['operationId'], all(c in a['responses'] for c in ('200','400','404','409')), 'pages' in f, 'pages' in s, 'conversationId' in s)"` | `AttachDocument True True True True` |
| 19 | `cd $W && grep -c '/documents/{id}/attach' services/titration/README.md; grep -c 'document-in-another-conversation' services/titration/README.md; grep -c 'document-too-many-pages' services/titration/README.md` | Three numbers, each `1` or more |
| 20 | `cd $W/services/titration && PRE dotnet test --filter "FullyQualifiedName~Titration.Tests.Documents" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` (these tests cover the handler rules, the other-Organization case and the log line of the attach) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the lines of Preconditions pasted first:

```sh
for i in $(cat $X-ids.txt 2>/dev/null); do curl -s -o /dev/null -X DELETE $T/documents/$i "${O[@]}"; done; rm -f $X-*
```
