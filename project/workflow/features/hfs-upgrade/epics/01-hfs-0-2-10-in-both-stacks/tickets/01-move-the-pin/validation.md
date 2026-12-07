# Validation 01 · Move the pin to HFS 0.2.10

Feature: `hfs-upgrade` · Epic: `01-hfs-0-2-10-in-both-stacks` · Ticket: `01-move-the-pin`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300, HFS http://localhost:5470.
```

Commands run in /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade.

Ready when: `GET http://localhost:5462/health` answers 200.

## Preconditions

- Docker and Node are available (the integration tests start their own containers).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:5462/health` | 200; the body has `"hfs":{"status":"ready","version":"0.2.10"}` |
| 2 | `curl -s http://localhost:5470/health` | 200; the body has `"version":"0.2.10"` |
| 3 | `grep -n "0\.2\.8" apphost/apphost.cs apphost/README.md apphost/hie/s3_fixture.py services/titration/README.md packages/fhir-load/README.md packages/fhir-load/src/views.ts services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs services/titration/Titration.Tests/Sources/Impact/HieEngineImpactIntegrationTests.cs` | No output |
| 4 | `grep -c "hfs:0.2.10" services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs services/titration/Titration.Tests/Sources/Impact/HieEngineImpactIntegrationTests.cs apphost/hie/s3_fixture.py` | Each of the three files counts 1 or more |
| 5 | `dotnet test services/titration/Titration.Tests --filter "FullyQualifiedName~HfsViewsIntegrationTests|FullyQualifiedName~HieEngineImpactIntegrationTests"` | Ends with `Failed: 0` and `Passed:` above 0, exit code 0 |
| 6 | `python3 -I apphost/hie/s3_fixture_test.py; echo exit=$?` | The last line is `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
