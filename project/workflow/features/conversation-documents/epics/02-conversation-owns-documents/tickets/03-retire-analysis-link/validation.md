# Validation 03 · The link between a document and an analysis is retired

Feature: `conversation-documents` · Epic: `02-conversation-owns-documents` · Ticket: `03-retire-analysis-link`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure (`git grep` and `grep` only count matches). The whole feature is implemented and other validators run at the same time.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- Every command runs from `/home/andres/Helios/titration/.claude/worktrees/conversation-documents` unless it starts with its own `cd`. A command may take up to ten minutes (steps 12 to 15 build and run tests); it has timed out only after that. No command runs in watch mode.
- This validation runs `dotnet test`; the orchestrator runs it alone, not beside another validation that builds the .NET solution.
- `git grep` reads tracked files only, so generated clients and build output do not count.
- The sample exists: `ls packages/ui/fixtures/documents/action-list.txt` prints the path.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:5362/openapi/v1.json \| python3 -c "import json,sys; p=json.load(sys.stdin)['paths']; ids={o['operationId'] for v in p.values() for o in v.values() if isinstance(o,dict) and 'operationId' in o}; print(sorted(ids & {'LinkDocument','ListAnalysisDocuments'}), sorted(ids & {'UploadDocument','GetDocument','DownloadDocument','AttachDocument','DeleteDocument','DeleteConversationDocuments'}), [k for k in p if k in ('/documents/{id}/link','/analyses/{id}/documents')])"` | `[] ['AttachDocument', 'DeleteConversationDocuments', 'DeleteDocument', 'DownloadDocument', 'GetDocument', 'UploadDocument'] []` |
| 2 | `curl -s http://localhost:5362/openapi/v1.json \| python3 -c "import json,sys; d=json.load(sys.stdin); s=d['components']['schemas']; print(sorted(s['Document']['properties'])); print(sorted(d['paths']['/documents']['post']['requestBody']['content']['multipart/form-data']['schema']['properties'])); print('documents' in s['DeletePreview']['properties'], sorted(k for k in ('versions','runs') if k in s['DeletePreview']['properties']))"` | Three lines: `['conversationId', 'createdAt', 'createdBy', 'id', 'mediaType', 'name', 'pages', 'sizeBytes']`, then `['file', 'pages']`, then `False ['runs', 'versions']` |
| 3 | `curl -s -X POST http://localhost:5362/documents -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -F 'file=@packages/ui/fixtures/documents/action-list.txt;type=text/plain' \| tee /tmp/cd-e02-t03-up.json \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['id'].startswith('doc_'), 'analysisId' in d)"` | `True False` |
| 4 | `ID=$(python3 -c "import json; print(json.load(open('/tmp/cd-e02-t03-up.json'))['id'])"); curl -s -o /dev/null -w '%{http_code}\n' -X POST http://localhost:5362/documents/$ID/link -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -d '{"analysisId":"x"}'` | `404` or `405` (the route does not exist) |
| 5 | `git grep -lE "LinkDocument\|ListAnalysisDocuments\|ListLinkedTo\|titration_list_documents\|documents_by_analysis" -- services apps packages ':(exclude)*.sql' \| wc -l` | `0` |
| 6 | `git grep -lE "AnalysisId\|analysisId\|analysis_id" -- services/titration/Titration.Domain/Documents services/titration/Titration.Application/Documents services/titration/Titration.Api/Documents services/titration/Titration.Infrastructure/Documents services/mcp/Titration/DocumentTools.cs apps/web/src/services/documents \| wc -l` | `0` |
| 7 | `git grep -lE "linkDocument\|listDocuments" -- apps/web/src/services/documents apps/web/src/stores/documents.ts \| wc -l` | `0` |
| 8 | `git grep -l "documentIds" -- services/mcp services/assistant/.agent \| wc -l` | `0` |
| 9 | `grep -liE "drop column.*analysis_id" services/titration/Titration.Infrastructure/Database/Migrations/*.sql \| grep -vc "014_documents.sql"` | `1` |
| 10 | `grep -c "titration_get_document" services/mcp/README.md; grep -c "titration_list_documents" services/mcp/README.md; grep -cE "/documents/\{id\}/link\|/analyses/\{id\}/documents" services/titration/README.md` | `1` or more, then `0`, then `0` |
| 11 | `grep -E "^\| (124\|127) \|" docs/design/05-pending.md \| grep -c "conversation-documents"` | `2` |
| 12 | `cd services/titration && PRE dotnet test --filter "FullyQualifiedName~Titration.Tests.Documents\|FullyQualifiedName~DeleteAnalysis" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` (deleting an analysis touches no document; the preview counts none) |
| 13 | `cd services/mcp && PRE dotnet test Titration.Mcp.Tests --filter "FullyQualifiedName~DocumentTool\|FullyQualifiedName~TitrationToolTests" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` |
| 14 | `PRE pnpm --filter @titration/web check > /tmp/cd-e02-t03-web.txt 2>&1 && echo CHECK-OK; grep -c "error TS" /tmp/cd-e02-t03-web.txt` | `CHECK-OK` then `0` |
| 15 | `PRE pnpm --filter @titration/web exec vitest run src/services/documents src/stores/documents.test.ts src/pages/analyses/AnalysisDelete.test.tsx 2>&1 \| grep -E 'Tests +' \| tail -1` | One line with `passed` and a count of 1 or more, and no `failed` |
| 16 | `PRE pnpm --filter @titration/assistant exec vitest run src/conversation/infrastructure/agent-knowledge-files.spec.ts src/conversation/infrastructure/skill-library.spec.ts 2>&1 \| grep -E 'Tests +' \| tail -1` | One line with `passed` and a count of 1 or more, and no `failed` (the agent files still load after the mention was removed) |

In steps 5 to 8 `git grep` prints nothing when no file matches, so `wc -l` prints `0`.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
ID=$(python3 -c "import json; print(json.load(open('/tmp/cd-e02-t03-up.json'))['id'])"); curl -s -o /dev/null -X DELETE http://localhost:5362/documents/$ID -H 'X-Organization-Id: northgate-health'; rm -f /tmp/cd-e02-t03-*
```
