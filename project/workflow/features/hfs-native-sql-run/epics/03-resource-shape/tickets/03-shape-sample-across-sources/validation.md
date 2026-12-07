# Validation 03 · The sample is spread across the sources that loaded the type

Feature: `hfs-native-sql-run` · Epic: `03-resource-shape` · Ticket: `03-shape-sample-across-sources`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The sample data of `validation-common.md` is loaded.
- No other validator uses the resource type `List`. This validator's resources have ids `val-ss-*`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s "${FH[@]}" "$F/Patient?_tag=urn:helios:hie:source%7Cnone-such&_summary=count"` and `curl -s -w '\n%{http_code}' "${H[@]}" $T/analyses/data/shape/Patient > /tmp/val-ss-patient.txt; tail -1 /tmp/val-ss-patient.txt` | The first shows `"total":0`; the second prints `200`, and in the file `sampled` is the smaller of `count` and 200 |
| 2 | `curl -s -w '\n%{http_code}' "${H[@]}" $T/sources > /tmp/val-ss-sources.txt; tail -1 /tmp/val-ss-sources.txt` | `200`. If the list holds no source, or the status is not 200, skip steps 3 to 6 and say so in the report; otherwise note the `id` of the first source as `S` |
| 3 | `curl -s -o /dev/null -w '%{http_code}\n' -X PUT "${FH[@]}" -H 'Content-Type: application/fhir+json' $F/List/val-ss-old -d '{"resourceType":"List","id":"val-ss-old","meta":{"tag":[{"system":"urn:helios:hie:source","code":"S"}]},"status":"current","mode":"working","title":"val"}'` with `S` replaced by the id of step 2 | `200` or `201` |
| 4 | `for i in $(seq 1 250); do curl -s -o /dev/null -X PUT -H 'X-Tenant-ID: northgate-health' -H 'Content-Type: application/fhir+json' http://localhost:5370/List/val-ss-$i -d "{\"resourceType\":\"List\",\"id\":\"val-ss-$i\",\"status\":\"current\",\"mode\":\"working\"}"; done; curl -s "${FH[@]}" "$F/List?_summary=count"` | `"total":251` |
| 5 | `curl -s "${FH[@]}" "$F/List?_sort=-_lastUpdated&_count=200&_elements=id" \| grep -c val-ss-old` | `0` (the tagged resource is not among the newest 200) |
| 6 | `curl -s -w '\n%{http_code}' "${H[@]}" $T/analyses/data/shape/List > /tmp/val-ss-list.txt; tail -1 /tmp/val-ss-list.txt`; read `sampled` and the element with `path` `title` | `200`; `sampled` is 200; `title` is listed with `filled` 1 |
| 7 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~ResourceShape" --logger "console;verbosity=normal" 2>&1 \| grep -i -E "^\s*Passed .*(source\|spread\|share)" \| head -5` | At least two passed tests whose names speak of sources |
| 8 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~ResourceShape\|FullyQualifiedName~HfsAnalysisDataSourceTests" 2>&1 \| tail -3` | The run ends with 0 failed |
| 9 | `cd $W && grep -n -i "source" services/titration/README.md \| grep -i -c "sample"` | 1 or more |

## Pass

Every step's "Expect" matched (steps skipped by step 2 count as matched).

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE -H 'X-Tenant-ID: northgate-health' http://localhost:5370/List/val-ss-old; for i in $(seq 1 250); do curl -s -o /dev/null -X DELETE -H 'X-Tenant-ID: northgate-health' http://localhost:5370/List/val-ss-$i; done; rm -f /tmp/val-ss-*.txt
```
