# Epic 02 · The views list survives a view that cannot be read

Feature: `hfs-upgrade-and-view-failures` · Status: see `state.json`

## Goal

When one view of the catalog cannot be read, the views list and the all-views profile still answer with every view: the one that failed is marked as not available and the others carry their figures. The whole answer is "not available" only when the FHIR server itself does not answer.

## Why this is one testable unit

Two endpoints, checked with curl: a broken view is published on the stack's HFS, both endpoints are asked, the broken view is removed, both are asked again.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-upgrade-and-view-failures up
```

Open: http://localhost:5262/health. Ready when: it answers 200 with `"status":"ok"`.

The broken view, published on the stack's HFS (answers 201 the first time, 200 after):

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X PUT http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health" -H "Content-Type: application/fhir+json" -d '{"resourceType":"ViewDefinition","id":"broken_view","url":"http://titration.helios/views/broken_view","name":"broken_view","status":"active","description":"Broken on purpose","resource":"Practitioner","select":[{"column":[{"name":"c","path":"nope()","type":"string"}]}]}'
```

Removed with `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health"`.

## Scenarios

### S1 · One broken view does not hide the others

- Given: the stack is up and `broken_view` is published.
- When: `curl -s -w '\n%{http_code}' http://localhost:5262/analyses/views -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"`.
- Then: 200. The list holds the seven sample views with `"available":true` and a row count, and `broken_view` with `"available":false`, `"rowCount":null` and its one column `c`.

### S2 · The all-views profile keeps the other views

- Given: the same.
- When: `curl -s -w '\n%{http_code}' http://localhost:5262/analyses/views/profile -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"`.
- Then: 200. `broken_view` carries a `problem`; the seven sample views carry none and their `rows` are above 0.

### S3 · Back to normal

- Given: `broken_view` was removed.
- When: the request of S1 again.
- Then: 200 with seven views, all `"available":true`.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-list-views-availability` | M | none | The views list returns every catalog view with its availability; 503 only when HFS is not ready or the catalog cannot be listed |
| `02-data-profile-availability` | S | `02-views-survive-a-broken-view/01-list-views-availability` | The all-views profile marks the view that failed and profiles the rest |
