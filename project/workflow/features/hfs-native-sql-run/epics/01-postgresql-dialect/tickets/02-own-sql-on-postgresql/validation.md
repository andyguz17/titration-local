# Validation 02 · The statements Titration writes for HFS work on PostgreSQL

Feature: `hfs-native-sql-run` · Epic: `01-postgresql-dialect` · Ticket: `02-own-sql-on-postgresql`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The sample data of `validation-common.md` is loaded.
- This validator's views are named `val_os_*`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | V with name `val_os_observations`, resource `Observation` and columns `[{"name":"id","path":"id","description":"The observation id"},{"name":"status","path":"status","description":"Its status"},{"name":"value","path":"value.ofType(Quantity).value","type":"decimal","description":"The measured value"},{"name":"effective","path":"effective.ofType(dateTime)","type":"dateTime","description":"When it was measured"}]` | Last line `201` |
| 2 | V with name `val_os_patients`, resource `Patient` and columns `[{"name":"id","path":"id","description":"The patient id"},{"name":"active","path":"active","type":"boolean","description":"Whether the record is in use"},{"name":"birth_date","path":"birthDate","type":"date","description":"The date of birth"},{"name":"gender","path":"gender","description":"The administrative gender"}]` | Last line `201` |
| 3 | Up to 24 times, 5 seconds apart: `curl -s "${H[@]}" $T/analyses/views/profile > /tmp/val-os-profile.json; grep -c val_os_patients /tmp/val-os-profile.json` until above 0 and the file also holds `val_os_observations` | Both names are in the file within the 24 tries |
| 4 | In `/tmp/val-os-profile.json`, read the items `val_os_observations` and `val_os_patients` | Neither has a `problem`; `rows` is above 0 for both; every column of both has `filledPercent` and `distinct` |
| 5 | In the same items, read `value`, `effective`, `active` and `birth_date` | `value` and `effective` have `filledPercent` above 0; `active` has a `filledPercent` between 0 and 100 (0 is right when the sample has no `active`); `birth_date` has `filledPercent` above 0. If `effective` or `birth_date` carries `from` and `to`, each is a `yyyy-MM-dd` day and `from` is not after `to` |
| 6 | `curl -s "${H[@]}" $T/analyses/views > /tmp/val-os-views.json`; take the `id` of `val_os_observations` as `VID`; `curl -s -o /tmp/val-os-sample.json -w '%{http_code}\n' "${H[@]}" $T/analyses/views/VID/sample`; `curl -s -o /tmp/val-os-facts.json -w '%{http_code}\n' "${H[@]}" $T/analyses/views/VID/facts` | Both print `200`; the sample has rows with the four columns |
| 7 | A (page analysis `A1`); `curl -s -w '\n%{http_code}\n' "${H[@]}" $T/analyses/A1/views/val_os_observations/profile` | Last line `200`; the body has `columns` |
| 8 | `docker ps \| grep 5370`; take the container id as `C`; `docker logs C 2>&1 \| grep -c -i "operator does not exist\|invalid input syntax"` | `0` |
| 9 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~DataProfileTests\|FullyQualifiedName~HfsViewsIntegrationTests" 2>&1 \| tail -5` | The run ends with 0 failed and more than 0 passed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/val-os-*.json
```

and the teardown of views of `validation-common.md` with prefix `val_os_`.
