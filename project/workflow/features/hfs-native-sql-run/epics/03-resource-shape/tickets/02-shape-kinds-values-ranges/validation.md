# Validation 02 · The shape answers kinds, reference targets, code values, ranges and extensions

Feature: `hfs-native-sql-run` · Epic: `03-resource-shape` · Ticket: `02-shape-kinds-values-ranges`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The sample data of `validation-common.md` is loaded.
- Two test resources of type `Basic` exist in HFS (no other validator uses `Basic`). Create each with `curl -s -o /dev/null -w '%{http_code}\n' -X PUT "${FH[@]}" -H 'Content-Type: application/fhir+json' $F/Basic/<id> -d '<json>'` (expect `200` or `201`):
  - id `val-sk-1`: `{"resourceType":"Basic","id":"val-sk-1","code":{"coding":[{"system":"http://example.org/val","code":"probe"}]},"created":"2024-03-05","extension":[{"url":"http://example.org/val/flag","valueCode":"on"},{"url":"http://example.org/val/note","valueString":"val-secret-note-alpha"}]}`
  - id `val-sk-2`: `{"resourceType":"Basic","id":"val-sk-2","code":{"coding":[{"system":"http://example.org/val","code":"probe"}]},"created":"2025-11-20","extension":[{"url":"http://example.org/val/flag","valueCode":"off"},{"url":"http://example.org/val/note","valueString":"val-secret-note-beta"}]}`

## Steps

A shape is read with `curl -s -w '\n%{http_code}' "${H[@]}" $T/analyses/data/shape/<Type> > /tmp/val-sk-<type>.txt`.

| # | Do | Expect |
|---|---|---|
| 1 | Read the shape of `Observation`; `tail -1` of the file | `200` |
| 2 | In its `elements`, read the entry with `path` `status` | `kind` is `code`; `values` is a list of items with `value` and `count` that includes the value `final`; when the list has fewer than 20 items its counts add up to the entry's `filled` |
| 3 | Read the entry with `path` `subject` | `kind` is `reference`; `targets` includes `Patient` |
| 4 | Read the entries whose `kind` is `date` | At least one exists; each one that has `from` has `to`, both are `yyyy-MM-dd`, and `from` is not after `to` |
| 5 | Read the entries whose `kind` is `number` | At least one exists with `min` and `max`, and `min` is not above `max` |
| 6 | Read `count`, `sampled`, and the `codedValues` entry with `path` `code.coding` | `count` equals the `total` of `curl -s "${FH[@]}" "$F/Observation?_summary=count"`; `sampled` is between 1 and 200; the entry exists and its first value has its highest `count` |
| 7 | Read the shape of `Patient`; in its `elements` read `gender` and `name.family` | `gender` has `kind` `code` and `values`; `name.family` has `kind` `text` and no `values` field |
| 8 | `curl -s "${FH[@]}" "$F/Patient?_count=3"`; note for each of the three patients `name[0].family` and `id`; `grep -c -F -e '<family 1>' -e '<family 2>' -e '<family 3>' -e '<id 1>' -e '<id 2>' -e '<id 3>' /tmp/val-sk-patient.txt` | `0` |
| 9 | Read the shape of `Basic`; `grep -o 'extension\[[^]]*\][^"]*' /tmp/val-sk-basic.txt \| sort -u` | The list has `extension[http://example.org/val/flag].valueCode` and `extension[http://example.org/val/note].valueString` |
| 10 | In the `Basic` shape, read the entries of those two paths and of `created` | The `valueCode` entry has `kind` `code` and `values` with `on` and `off`, each with count 1; the `valueString` entry has `kind` `text` and no `values`; `created` has `kind` `date`, `from` `2024-03-05` and `to` `2025-11-20` |
| 11 | `grep -c "val-secret-note" /tmp/val-sk-basic.txt` | `0` |
| 12 | M `initialize`; M with a `tools/call` of `titration_get_resource_shape` for `Basic`; `grep -c 'example.org/val/flag'` in the answer and `grep -c 'val-secret-note'` in the answer | Above 0, and `0` |
| 13 | `cd $W && git diff origin/main -- docs/decisions/0037-*.md \| grep -c "^+"` and `\| grep -c "^-[^-]"` | Above 0, and `0` |
| 14 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~ResourceShape" 2>&1 \| tail -3` | The run ends with 0 failed and more than 0 passed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE -H 'X-Tenant-ID: northgate-health' http://localhost:5370/Basic/val-sk-1; curl -s -o /dev/null -X DELETE -H 'X-Tenant-ID: northgate-health' http://localhost:5370/Basic/val-sk-2; rm -f /tmp/val-sk-*.txt
```
