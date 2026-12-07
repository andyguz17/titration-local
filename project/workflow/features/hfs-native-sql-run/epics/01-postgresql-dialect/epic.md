# Epic 01 · PostgreSQL is the dialect

Feature: `hfs-native-sql-run` · Status: see `state.json`

## Goal

HFS runs on PostgreSQL in every stack, and with the HFS that contains hfs#2958 the SQL of `$sql-run` runs as PostgreSQL. Titration's own statements work there, the SQL check of the code service is done by PostgreSQL, and the texts given to the Assistant and kept in the docs say PostgreSQL.

## Why this is one testable unit

A person starts the stack, loads the sample, makes a view with typed columns and reads the data profile with `curl`; writes a calculation in PostgreSQL syntax and sees it accepted, and one with a mistake and sees PostgreSQL's message; and reads the description of `hfs_run_sql`.

## Start

```sh
Hfs__Image=hfs Hfs__ImageTag=local python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-native-sql-run up
```

(`hfs:local` is the image built from HFS `main`; once the release is pinned the two variables are not needed.) Open: http://localhost:5374. Ready when: the Shell shows. Load the sample as `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md` says.

## Scenarios

### S1 · HFS stores its data in PostgreSQL

- Given: the stack is up
- When: `docker ps | grep 5370` and then `docker inspect <that container id> | grep HFS_STORAGE_BACKEND`
- Then: the line reads `HFS_STORAGE_BACKEND=postgres`

### S2 · The data profile works on typed columns

- Given: the sample is loaded and a view over `Observation` with a decimal column and a date-time column exists
- When: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views/profile`, repeated until the view is listed
- Then: the view has no `problem` and each of its columns has `filledPercent` and `distinct`

### S3 · PostgreSQL checks the SQL of a calculation

- Given: a page analysis and a view
- When: a calculation `select code::text from <view>` is written, then one that names a column that does not exist
- Then: the first is accepted; the second is refused with a problem whose message ends in `does not exist`

### S4 · The Assistant is told PostgreSQL

- Given: the mcp service is up
- When: `tools/list` is read
- Then: the description of `hfs_run_sql` says PostgreSQL and does not say SQLite

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-hfs-on-postgresql-everywhere` | L | none | HFS on PostgreSQL under Aspire and in the tests that start a real HFS |
| `02-own-sql-on-postgresql` | M | `01` | The statements Titration writes for HFS work on PostgreSQL |
| `03-statement-check-postgresql` | L | none | The SQL check is done by PostgreSQL |
| `04-assistant-texts-docs-adr` | S | `03` | Tool texts, comments, READMEs and the ADR say PostgreSQL |
