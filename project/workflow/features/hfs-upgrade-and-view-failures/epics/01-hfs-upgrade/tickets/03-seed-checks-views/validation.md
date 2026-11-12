# Validation 03 · The seed checks that every view answers

Feature: `hfs-upgrade-and-view-failures` · Epic: `01-hfs-upgrade` · Ticket: `03-seed-checks-views`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, HFS http://localhost:5270. Run file commands in /home/andres/Helios/titration/.claude/worktrees/hfs-upgrade-and-view-failures.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5270/health` prints `200`.

## Preconditions

- The stack holds the sample views (it does after `stack.py up`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `sh -n infra/compose/seed/load.sh; echo $?` | `0` |
| 2 | `curl -s 'http://localhost:5270/Patient?_summary=count' -H "X-Tenant-ID: northgate-health" \| grep -o '"total" *: *[0-9]*'` and note the number | A total is printed |
| 3 | `HFS_URL=http://localhost:5270 sh infra/compose/seed/load.sh --check-views; echo "exit $?"` | The last two lines are `seed: views answer: 7 of 7` and `exit 0` |
| 4 | Repeat step 2 | The same total as in step 2 (the check loaded nothing) |
| 5 | `sed 's/test_catalog/zz_missing/g' infra/compose/seed/views.json > /tmp/zz-views.json && HFS_URL=http://localhost:5270 SEED_VIEWS_FILE=/tmp/zz-views.json sh infra/compose/seed/load.sh --check-views; echo "exit $?"` | A line `seed: FAILED view zz_missing: observed 404, expected 200`, then `exit 1`; no `views answer` line |
| 6 | `grep -c "check-views" infra/compose/README.md` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/zz-views.json
```
