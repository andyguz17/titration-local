# Validation 01 · Measure and set the limits

Feature: `hfs-upgrade` · Epic: `03-limits-from-measurements` · Ticket: `01-measure-and-set-the-limits`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The Compose stack of this feature is up and seeded on empty volumes with the finished compose.yaml (the orchestrator starts it from /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade/infra/compose with project titration-hfs-upgrade, WEB_PORT=5480, and saves the seed's output to /home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade/seed.log). Web http://localhost:5480.
```

Commands run in /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade/infra/compose.

Ready when: `tail -n 1 /home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade/seed.log` starts with `seed: done`.

## Preconditions

- None. The data is the seeded dataset.

## Steps

`T` is the value of `HFS_SOF_SQLQUERY_TIMEOUT_SECS` printed in step 1, or 30 when step 1 does not print that variable.

| # | Do | Expect |
|---|---|---|
| 1 | `docker compose -p titration-hfs-upgrade --profile assistant config \| grep -E "HFS_(REQUEST_TIMEOUT\|SOF_SQLQUERY_TIMEOUT_SECS\|PG_STATEMENT_TIMEOUT_MS\|SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD)\|Hfs__TimeoutSeconds"` | Prints the limits that are set (possibly none). `HFS_REQUEST_TIMEOUT` and `HFS_SOF_SQLQUERY_TIMEOUT_SECS`, when present, hold the same number; neither is 300 unless the README's "HFS limits" table says 300 |
| 2 | Compare step 1 with the limits table under the heading "HFS limits" in `README.md` | Every setting printed in step 1 has the value its row gives; every row that says "HFS default" names a setting step 1 did not print |
| 3 | From step 1 and the README table, read the wait of titration, of the seed and of the MCP for HFS | Each is `T` + 5 or `T` + 10 (35 when nothing is set and `T` is 30) |
| 4 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5480/api/titration/analyses/views -o /tmp/hfs-upgrade-views.json -w '%{http_code}\n'` | `200`; the file lists 34 or more views |
| 5 | For every view id of step 4, one at a time: `curl -s -o /dev/null -m <T> -H 'X-Organization-Id: northgate-health' -w '%{http_code} %{time_total}\n' http://localhost:5480/api/titration/analyses/views/<id>/sample` | Every line starts with `200` and its time is below `T` |
| 6 | The same as step 5 with `/facts` in place of `/sample` | Every line starts with `200` and its time is below `T` |
| 7 | `docker compose -p titration-hfs-upgrade logs hfs \| grep -c -i "statement timeout"` | `0` |
| 8 | `grep -c "^## HFS limits\|^### HFS limits" README.md` and `grep -c "0\.2\.10" README.md` | Both 1 or more |
| 9 | Count the rows of the measurement table under "HFS limits" in `README.md` | One row per view of step 4 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/hfs-upgrade-views.json
```
