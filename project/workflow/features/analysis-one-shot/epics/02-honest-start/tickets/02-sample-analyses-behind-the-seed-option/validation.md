# Validation 02 · Sample analyses behind the seed option

Feature: `analysis-one-shot` · Epic: `02-honest-start` · Ticket: `02-sample-analyses-behind-the-seed-option`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`. Needs Docker and the .NET 10 SDK. A fresh PostgreSQL volume is needed for steps 1 to 4: stop any running stack and remove the Aspire PostgreSQL volume for this repository first (`docker volume ls` shows it; remove the one named for titration's postgres; never touch `titration-hfs-data` or any OviGen volume).

```sh
pnpm --filter @titration/titration test
cd apphost && aspire run
```

Ready when: `GET http://localhost:5162/health` answers 200.

## Preconditions

- Fresh PostgreSQL volume as described above.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/folders` | 200; `items` has exactly one entry whose name is `Unsorted` |
| 2 | `curl -s -H "X-Organization-Id: northgate-health" "http://localhost:5162/analyses?folder=unsorted"` | 200; `{"items":[]}` |
| 3 | Stop `aspire run`. Remove the same PostgreSQL volume again. Start `cd apphost && aspire run -- --Titration:SeedSamples=true` and wait for health 200 | Stack running |
| 4 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/folders` | 200; more than one folder, one of them named `Pending at discharge` |
| 5 | `curl -s -H "X-Organization-Id: northgate-health" "http://localhost:5162/analyses?folder=<id of Pending at discharge from step 4>"` | 200; an item named `Tests Pending at Discharge` |
| 6 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/<id from step 5>/runs` | 200 with an items list (may be empty: main never seeded runs either; they come from the weekly scan or a manual run) |
| 7 | `grep -c "Titration:SeedSamples" apphost/README.md` | At least 1 |
| 8 | `pnpm --filter @titration/titration test` | Exit 0, or exactly one failure, ExecutionFailureTests.Lost_cleanup_acknowledgement (File.SetUnixFileMode, environmental on Windows, file identical to main) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Stop `aspire run`. Leave the volume with the sample in place for later validations.
