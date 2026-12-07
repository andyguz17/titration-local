# Epic 02 · A query that runs out of time says so

Feature: `hfs-upgrade` · Status: see `state.json`

## Goal

When HFS stops a query because it ran past its time limit, Titration reports it as a timeout, "Timed out after N s", exactly as it did on HFS 0.2.8. Without this, HFS 0.2.10's new answer would be read as "the data is not available", which sends the person to look for an outage that does not exist.

## Why this is one testable unit

The outcome is one sentence a person can read: the reason a run or a calculation gives when it failed for time. It is checked by a test that drives a real HFS 0.2.10 container past its limit, and by reading HFS's own answer with one request.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-upgrade up
```

Open: http://localhost:5474. Ready when: `GET http://localhost:5462/health` answers 200.

## Scenarios

### S1 · HFS answers a query out of time as a timeout

- Given: the Aspire stack of slot 3 is up, and HFS keeps its default limit of 30 seconds for a query
- When: the person sends HFS a query that never finishes in time:
  `curl -s -o /dev/null -w '%{http_code} %{time_total}\n' -X POST 'http://localhost:5470/$sql-run' -H 'X-Tenant-ID: northgate-health' -H 'Content-Type: application/fhir+json' -d '{"resourceType":"Parameters","parameter":[{"name":"_format","valueCode":"json"},{"name":"subjectResource","resource":{"resourceType":"Library","status":"active","type":{"coding":[{"system":"https://sql-on-fhir.org/ig/CodeSystem/LibraryTypesCodes","code":"sql-query"}]},"content":[{"contentType":"application/sql","data":"V0lUSCBSRUNVUlNJVkUgbihpKSBBUyAoU0VMRUNUIDEgVU5JT04gQUxMIFNFTEVDVCBpKzEgRlJPTSBuKSBTRUxFQ1QgY291bnQoKikgRlJPTSBu"}]}}]}'`
  (the SQL is `WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM n) SELECT count(*) FROM n`)
- Then: after about 30 seconds the line printed starts with `504`

### S2 · Titration reports it as "Timed out"

- Given: the worktree at /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade, Docker running
- When: the person runs `dotnet test services/titration/Titration.Tests --filter "FullyQualifiedName~A_statement_past_the_time_HFS_gives_it_is_timed_out"`
- Then: the run ends with `Failed: 0, Passed: 1`; that test starts a real HFS 0.2.10, sends it a statement that runs past its limit and checks that Titration's reason is `Timed out after N s`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-recognise-the-timeout-answer` | M | `01-hfs-0-2-10-in-both-stacks/01-move-the-pin` | Titration and the MCP read HFS 0.2.10's timeout answer as a timeout |
