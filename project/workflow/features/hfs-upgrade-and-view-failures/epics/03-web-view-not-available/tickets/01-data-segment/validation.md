# Validation 01 · The Data segment shows a view that is not available

Feature: `hfs-upgrade-and-view-failures` · Epic: `03-web-view-not-available` · Ticket: `01-data-segment`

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
| 1 | Open http://localhost:5274/analyses/tests-pending-at-discharge/editor and choose `Data` in the segmented control above the list | The list shows 8 views, `broken_view` among them |
| 2 | Read the `broken_view` row | Its second line is exactly `Not available right now`; the text `Broken on purpose` is not in the row; an icon sits before the name |
| 3 | Read the `encounters` row | Its second line holds a description and a number followed by `discharges`; it does not say `Not available right now` |
| 4 | Look for the text `Views are not available right now.` on the page | Not present |
| 5 | Click the `broken_view` row | The detail's title is `broken_view`; it shows `This view is not available right now. Its rows and figures cannot be shown. The other views are not affected.` and a button `Try again` |
| 6 | Read the button `Query this view` | Present and disabled |
| 7 | Read the sections of the detail | `Columns` lists `c`; the text `Not shown while the view is not available.` appears exactly 2 times |
| 8 | Read the network requests made since step 5 | None to a URL containing `/views/broken_view/` |
| 9 | Run `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health"`, then click `Try again` | The command prints `200` or `204`; the list shows 7 views, none with `Not available right now`; the band text of step 5 is gone |
| 10 | Click the `encounters` row | A detail with `Columns` and figures; no `Not shown while the view is not available.` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE http://localhost:5270/ViewDefinition/broken_view -H "X-Tenant-ID: northgate-health"
```
