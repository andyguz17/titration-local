# Epic 05 · The HFS release, and the numbers on 19 million resources

Feature: `hfs-native-sql-run` · Status: see `state.json`

## Goal

The repository runs the first HFS release that contains hfs#2958 instead of a local build, and says so to HFS (the SQL it sends is declared PostgreSQL). On a database the size of a small real one (the HFS Synthea corpus: 18,955,865 resources, 11,704 patients) the reads the Assistant and the pages make are measured and written down, and the limit of a calculation is set from those numbers.

## Why this is one testable unit

A person reads which HFS image each stack runs, and opens `infra/compose/README.md` to find the table of measured times on the 19 million corpus and the limits derived from it; with the Compose stack of the measurement up, they repeat any read of the table with `curl` and get a time of the same order.

## Start

For the pin (the stack on the released image, no override):

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-native-sql-run up
```

Open: http://localhost:5374. Ready when: the Shell shows.

For the measurement, the Compose stack of this feature, started and seeded by the orchestrator from `/home/andres/Helios/titration/.claude/worktrees/hfs-native-sql-run/infra/compose` with project `titration-hfs-native-sql-run` and `WEB_PORT=5380`. Open: http://localhost:5380. Ready when: `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/seed.log` ends with `seed: done`.

## Scenarios

### S1 · Every stack runs the release

- Given: the feature is finished
- When: `grep -rn "heliossoftware/hfs" apphost infra/compose services --include=*.cs --include=*.yaml --include=*.py` in the worktree
- Then: every line names the same tag, later than 0.2.10; with the stack up, `docker ps | grep 5370` shows that tag

### S2 · The numbers are written down

- Given: the measurement ran
- When: `infra/compose/README.md` is opened at "HFS limits"
- Then: a table for the 19 million corpus lists, with seconds, making a view on the largest type, reads of 1, 50 and 500 rows, a grouped count, a join of two views and a full data profile pass, plus how long the load took

### S3 · The limit follows the numbers

- Given: the table of S2
- When: the limits table of the same section is read
- Then: the calculation limit is the one the stated rule gives for the slowest measured calculation, and the Compose file and the apphost hold that number

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-pin-hfs-release` | S | `01-postgresql-dialect/02` | The tag of the HFS release everywhere; the SQL declared PostgreSQL; the dead row cap removed |
| `02-measure-20m` | M | `01`, `02-long-calculations-and-views/01` | Load the Synthea corpus, measure, write the numbers, set the calculation limit |
