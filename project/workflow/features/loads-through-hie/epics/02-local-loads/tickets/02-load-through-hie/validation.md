# Validation 02 · fhir-load loads the sample through an HIE source

Feature: `loads-through-hie` · Epic: `02-local-loads` · Ticket: `02-load-through-hie`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, mcp http://localhost:5360, HFS http://localhost:5370, HIE http://localhost:5371.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5371/health` prints `200`.

## Preconditions

- Every `pnpm` command runs in `/home/andres/Helios/titration/.claude/worktrees/loads-through-hie`.
- The orchestrator runs step 1 before the other validators start when the sample is not loaded yet; when `curl -s http://localhost:5371/api/sources/northgate-sample` already shows `"sent":32452`, step 1 expects the `already loaded` line instead of `Loaded`.
- Other validators deliver data and create views named `val_*` on this stack at the same time; ignore sources and views you did not create.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/fhir-load load --hie http://localhost:5371` (at most 10 min) | Exit code 0; the last line starts with `Loaded` and holds `32452` and `northgate-sample` (or is `already loaded`, see Preconditions) |
| 2 | For Patient, Encounter, ServiceRequest, Specimen, Observation, DiagnosticReport: `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/<Type>?_summary=count'` | Totals at least 1711, 2000, 8883, 8472, 8472, 2671 in that order (Patient, Encounter, ServiceRequest, Specimen and DiagnosticReport exactly those) |
| 3 | `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/Library?_summary=count'` and `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/ViewDefinition?name=patients&_summary=count'` | Both `"total":0` |
| 4 | `curl -s http://localhost:5371/api/sources/northgate-sample` | `"name":"Northgate sample"`, `"format":"ndjson"`, `"sent":32452`, `"rejected":0`; `expect_every` is absent or null; `freshness` is not `late` |
| 5 | `pnpm --filter @titration/fhir-load load --hie http://localhost:5371` again | Exit code 0; the last line is `already loaded`; step 4's `sent` is still 32452 |
| 6 | `pnpm --filter @titration/fhir-load load --hie http://localhost:1; echo "exit $?"` | One line naming the connection failure, then `exit` with a number other than 0 |
| 7 | `pnpm --filter @titration/fhir-load load --url http://localhost:5370 --organization northgate-health; echo "exit $?"` | A usage line that names `--hie`; `exit` with a number other than 0; HFS was not called |
| 8 | `rm -rf /tmp/lth-gen-a /tmp/lth-gen-b && pnpm --filter @titration/fhir-load generate --out /tmp/lth-gen-a && pnpm --filter @titration/fhir-load generate --out /tmp/lth-gen-b && diff -r /tmp/lth-gen-a /tmp/lth-gen-b && ls /tmp/lth-gen-a` | `diff` prints nothing; nine files ending `.ndjson`, none named for views |
| 9 | At http://localhost:5374/data/sources (headless browser script, see the orchestrator's browser note), select "Northgate sample" | The page shows the source with its transform as "None needed" and no late state |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -rf /tmp/lth-gen-a /tmp/lth-gen-b
```
