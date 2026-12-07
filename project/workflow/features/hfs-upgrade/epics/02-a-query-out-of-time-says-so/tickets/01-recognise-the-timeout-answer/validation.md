# Validation 01 · Recognise HFS's timeout answer

Feature: `hfs-upgrade` · Epic: `02-a-query-out-of-time-says-so` · Ticket: `01-recognise-the-timeout-answer`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300, HFS http://localhost:5470.
```

Commands run in /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade.

Ready when: `GET http://localhost:5462/health` answers 200.

## Preconditions

- Docker is available (one test starts its own HFS container).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -m 60 -o /tmp/hfs-upgrade-timeout.json -w '%{http_code}\n' -X POST 'http://localhost:5470/$sql-run' -H 'X-Tenant-ID: northgate-health' -H 'Content-Type: application/fhir+json' -d '{"resourceType":"Parameters","parameter":[{"name":"_format","valueCode":"json"},{"name":"subjectResource","resource":{"resourceType":"Library","status":"active","type":{"coding":[{"system":"https://sql-on-fhir.org/ig/CodeSystem/LibraryTypesCodes","code":"sql-query"}]},"content":[{"contentType":"application/sql","data":"V0lUSCBSRUNVUlNJVkUgbihpKSBBUyAoU0VMRUNUIDEgVU5JT04gQUxMIFNFTEVDVCBpKzEgRlJPTSBuKSBTRUxFQ1QgY291bnQoKikgRlJPTSBu"}]}}]}'` | Prints `504` |
| 2 | `grep -c '"code":"timeout"' /tmp/hfs-upgrade-timeout.json` | `1` |
| 3 | `dotnet test services/titration/Titration.Tests --filter "FullyQualifiedName~A_statement_past_the_time_HFS_gives_it_is_timed_out"` | Ends with `Failed: 0` and `Passed: 1`, exit code 0 |
| 4 | `dotnet test services/titration/Titration.Tests --filter "FullyQualifiedName~HfsAnalysisDataSourceTests"` | Ends with `Failed: 0`, exit code 0 |
| 5 | `dotnet test services/mcp/Titration.Mcp.Tests --filter "FullyQualifiedName~Hfs_run_sql_out_of_time_gives_the_sentence_of_HFS"` | Ends with `Failed: 0` and `Passed: 1`, exit code 0 |
| 6 | `grep -c "query exceeded" services/titration/Titration.Infrastructure/Hfs/HfsCalls.cs` | `0` |
| 7 | `grep -n -i "35" services/mcp/README.md apphost/README.md \| grep -i -c "hfs"` | 1 or more |

If step 1 prints `400` or `422` (HFS refuses that statement), steps 1 and 2 count as not applicable and the result rests on steps 3 to 7; say so in the report.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/hfs-upgrade-timeout.json
```
