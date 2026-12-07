# Epic 02 · Long calculations and slow first reads

Feature: `hfs-native-sql-run` · Status: see `state.json`

## Goal

A calculation of an analysis may take longer than 30 seconds and still finish, while the reads a person or the Assistant waits on stay short. Making a view no longer removes a good view because its one-row test read ran out of time.

## Why this is one testable unit

A person writes a calculation that takes about 45 seconds, asks for it and sees it end `ok`; tries the same statement through `hfs_run_sql` and sees it stop at about 30 seconds; and reads the limits the HFS container runs with.

## Start

```sh
Hfs__Image=hfs Hfs__ImageTag=local python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-native-sql-run up
```

Open: http://localhost:5374. Ready when: the Shell shows. Load the sample as `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md` says.

## Scenarios

### S1 · A calculation of 45 seconds finishes

- Given: a page analysis with a SQL calculation sized to take between 40 and 90 seconds
- When: it is asked for and its result is read every few seconds
- Then: it is `running` past the 35th second and ends `ok` with its rows

### S2 · A read the Assistant waits on stays short

- Given: the same statement
- When: it is sent through the tool `hfs_run_sql`
- Then: the tool answers an error about time within 40 seconds

### S3 · A view with a slow first read is kept

- Given: the automated tests of view creation
- When: they run
- Then: the case "the test read ran out of time" keeps the view and answers that it was not checked; the case "HFS rejects the view" removes it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-calculation-deadline` | M | `01-postgresql-dialect/01` | Calculations and SQL blocks get their own limit; HFS's limits rise to it; interactive reads keep 30 s |
| `02-create-view-slow-read` | S | none | A test read that ran out of time keeps the view |
