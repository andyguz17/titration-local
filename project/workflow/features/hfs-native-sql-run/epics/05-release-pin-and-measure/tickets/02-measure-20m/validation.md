# Validation 02 · Measure on 19 million resources and set the calculation limit

Feature: `hfs-native-sql-run` · Epic: `05-release-pin-and-measure` · Ticket: `02-measure-20m`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The Compose stack of this feature is up and seeded with the Synthea corpus on the finished compose.yaml (the orchestrator starts it from /home/andres/Helios/titration/.claude/worktrees/hfs-native-sql-run/infra/compose with project titration-hfs-native-sql-run and WEB_PORT=5380, and saves the seed's output to /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/seed.log). Web http://localhost:5380.
```

Commands run in `/home/andres/Helios/titration/.claude/worktrees/hfs-native-sql-run/infra/compose`. `B=http://localhost:5380/api/titration`; `H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')`.

Ready when: `tail -n 1 /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/seed.log` starts with `seed: done`.

## Preconditions

- None. The data is the seeded corpus; the views are the ones the measurement made and the README names.

## Steps

`L` is the number of seconds of `HFS_SOF_SQLQUERY_TIMEOUT_SECS` printed in step 1.

| # | Do | Expect |
|---|---|---|
| 1 | `docker compose -p titration-hfs-native-sql-run --profile assistant config \| grep -E "image: .*hfs\|HFS_(REQUEST_TIMEOUT\|SOF_SQLQUERY_TIMEOUT_SECS\|PG_STATEMENT_TIMEOUT_MS\|SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD)\|Hfs__(TimeoutSeconds\|CalculationTimeoutSeconds)"` | The HFS image has a tag later than `0.2.10`; `HFS_REQUEST_TIMEOUT` and `HFS_SOF_SQLQUERY_TIMEOUT_SECS` hold the same `L`, 120 or more and a multiple of 60; `HFS_PG_STATEMENT_TIMEOUT_MS` is `L` times 1000; `Hfs__CalculationTimeoutSeconds` is `L` + 5; `Hfs__TimeoutSeconds` is 35 or absent; `HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD` is not printed |
| 2 | `curl -s "${H[@]}" $B/analyses/data/shape` | `Patient` with a count of 11704 or more; the counts add up to 18,955,865 or more |
| 3 | In `README.md`, under the heading "HFS limits", find the measurement on the Synthea corpus | It names a date, the HFS version of step 1 and the corpus (18,955,865 resources, 11,704 patients); its table has a row with a time, or with the words that it failed or ran out of time, for each of: making a view on the largest type; sample rows and facts of each measured view; 1, 50 and 500 rows plain; 1, 50 and 500 rows with a filter; a grouped count; a join of two views; a full data profile pass |
| 4 | In the same section, read the load figures, the names and resource types of the measured views, and what happens to a statement whose caller went away | All three are stated; when the statement runs on, an issue number is named and `gh issue view <number> --repo HeliosSoftware/titration --json state` answers |
| 5 | In the same section, read the rule for the calculation limit and the slowest calculation of the table, `S` seconds | Three times `S`, rounded up to the next full minute and not below 120, equals `L` (or `L` is 1800 and the README says the rule gave more) |
| 6 | Compare step 1 with the limits table of the README | Every setting printed in step 1 has the value its row gives |
| 7 | `cd /home/andres/Helios/titration/.claude/worktrees/hfs-native-sql-run && grep -n "HFS_REQUEST_TIMEOUT\|HFS_SOF_SQLQUERY_TIMEOUT_SECS\|HFS_PG_STATEMENT_TIMEOUT_MS\|CalculationTimeoutSeconds" apphost/apphost.cs` | The same `L` (and `L` times 1000, and `L` + 5) as step 1 |
| 8 | `curl -s "${H[@]}" $B/analyses/views -o /tmp/val-m-views.json -w '%{http_code}\n'`; for the view the README names on the largest type, with its id `VID`: `curl -s -o /dev/null -m 40 "${H[@]}" -w '%{http_code} %{time_total}\n' $B/analyses/views/VID/sample` | `200`; the list has the views the README names; the sample answers `200`, in a time within three times the README's figure for it |
| 9 | Make a page analysis: `curl -s -X POST $B/analyses/pages "${H[@]}" -d '{"title":"VAL measure","conversationId":"val-measure","origin":{"kind":"assistant"}}'` (note `A1`); write the grouped count the README gives as calculation `g` (`curl -s -X PUT $B/analyses/A1/calculations/g "${H[@]}" -d '{"language":"sql","code":"<the statement>","parameters":[],"reads":[]}'`); ask for it (`curl -s -X POST $B/analyses/A1/calculations/g/results "${H[@]}" -d '{"parameters":{},"refresh":true}'`, note `Q`); read `curl -s "$B/analyses/A1/calculation-results?ids=Q" "${H[@]}"` every 10 seconds for at most `L` + 60 seconds | It ends `ok`, in a time below `L` and within three times the README's figure for the grouped count |
| 10 | `docker compose -p titration-hfs-native-sql-run logs hfs 2>&1 \| grep -c -i "statement timeout"` after step 9 | The number did not grow during step 9 (compare with the same command run before it) |
| 11 | `grep -c "SEED_MANIFEST_URL=https://hfs-manual-test" README.md` and `grep -c "2026-11-17-v6" README.md` and `grep -n "^SEED_PREFIX\|^SEED_MANIFEST_URL" .env.example` | The first two are 1 or more; `.env.example` still names the TPAD v5 dataset as its default |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the Compose stack stays up; the orchestrator stops it).

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' http://localhost:5380/api/titration/analyses/A1 -o /dev/null; rm -f /tmp/val-m-views.json
```
