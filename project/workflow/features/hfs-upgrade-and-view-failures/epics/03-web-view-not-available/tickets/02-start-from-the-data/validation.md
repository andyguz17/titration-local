# Validation 02 · Start from the data: a view that cannot be picked

Feature: `hfs-upgrade-and-view-failures` · Epic: `03-web-view-not-available` · Ticket: `02-start-from-the-data`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, HFS http://localhost:5270.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5274` prints `200`.

## Preconditions

- Publish the broken view: `curl -s -o /dev/null -w '%{http_code}\n' -X PUT http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health" -H "Content-Type: application/fhir+json" -d '{"resourceType":"ViewDefinition","id":"broken_view","url":"http://titration.helios/views/broken_view","name":"broken_view","status":"active","description":"Broken on purpose","resource":"Practitioner","select":[{"column":[{"name":"c","path":"nope()","type":"string"}]}]}'` prints `201` or `200`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5274/analyses/new and click `Start from the data` in the left list | The detail's title is `Start from the data`; the label reads `0 of 8 views chosen` |
| 2 | Read the `broken_view` row | Its second line is exactly `Not available right now`; the row is disabled |
| 3 | Read the note under the list | It ends with `A view that is not available right now cannot be picked.` |
| 4 | Click the `broken_view` row (force the click if the tool refuses a disabled element) | The label still reads `0 of 8 views chosen` |
| 5 | Click the `encounters` row | The label reads `1 of 8 views chosen` |
| 6 | Run `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health"`, reload the page and click `Start from the data` | The command prints `200` or `204`; the label reads `0 of 7 views chosen`; no row says `Not available right now`; the note does not contain `cannot be picked` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health"
```
