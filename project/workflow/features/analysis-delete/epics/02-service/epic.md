# Epic 02 · The service deletes an analysis and says why when it cannot

Feature: `analysis-delete` · Status: see `state.json`

## Goal

One request to the titration service deletes an analysis with everything stored under it. Before deleting, a second request says what would be removed. A published analysis and an analysis with a run in progress are refused with a stable code and a plain sentence, and every analysis the service lists says whether it can be deleted.

## Why this is one testable unit

Someone with a terminal checks it with `curl` against the service: what a deletion would remove, the deletion itself, and each refusal. No page is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-delete up
```

Open: `http://localhost:5362/health`. Ready when: it answers 200. Every request carries `-H 'X-Organization-Id: northgate-health'`.

## Scenarios

### S1 · What a deletion would remove

- Given: the stack is up with the Northgate samples.
- When: `curl -s http://localhost:5362/analyses/tests-pending-at-discharge/delete-preview -H 'X-Organization-Id: northgate-health'`
- Then: 200 with `"allowed":false`, `"reason":"published"`, the title "Tests Pending at Discharge" and the numbers of versions, runs and documents.

### S2 · A draft is deleted for good

- Given: a draft created with `curl -s -X POST http://localhost:5362/analyses -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"Delete me"}'`; its `id` is in the answer.
- When: `curl -s -o /dev/null -w '%{http_code}' -X DELETE http://localhost:5362/analyses/<id> -H 'X-Organization-Id: northgate-health'`, then `GET` the same address.
- Then: the first answers `204`; the second answers `404` with code `analysis-not-found`.

### S3 · A published analysis is refused

- Given: the sample "Tests Pending at Discharge" is published.
- When: `curl -s -X DELETE http://localhost:5362/analyses/tests-pending-at-discharge -H 'X-Organization-Id: northgate-health'`
- Then: 409 with code `analysis_published` and the message "Deprecate it first."; the analysis is still in the library.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-delete-rules-and-preview` | M | none | The rules in one place, `deleteBlocked` on every analysis, and the preview query |
| `02-delete-analysis` | L | `02-service/01-delete-rules-and-preview` | The command, the endpoint, documents' files, refusals, the log line |
