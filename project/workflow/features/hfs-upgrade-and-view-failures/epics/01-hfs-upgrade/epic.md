# Epic 01 · HFS 0.2.8

Feature: `hfs-upgrade-and-view-failures` · Status: see `state.json`

## Goal

The stack runs HFS 0.2.8. The send-out column of `test_catalog` is written the way it was before the v0.1.5 workaround, and the seed asks every view for its rows after the load, so a view that does not answer fails the seed by name.

## Why this is one testable unit

Everything is visible from outside: the health page names the HFS version, a query over `test_catalog` answers with Yes and No, and the seed's check is one command with an exit code and one line of text.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-upgrade-and-view-failures up
```

Open: http://localhost:5274. Ready when: `curl -s http://localhost:5262/health` answers 200 with `"status":"ok"`.

## Scenarios

### S1 · The stack runs HFS 0.2.8

- Given: the stack of slot 1 is up.
- When: `curl -s http://localhost:5262/health` and `curl -s http://localhost:5270/health`.
- Then: the first shows `"hfs"` with `"status":"ready"` and `"version":"0.2.8"`; the second shows `"version":"0.2.8"`.

### S2 · test_catalog answers with the original expression

- Given: the stack is up with the sample data.
- When: the `$sql-run` request of `packages/fhir-load/README.md` is sent to http://localhost:5270 with `select is_send_out, count(*) as n from test_catalog group by is_send_out` and the label `test_catalog`.
- Then: 200, and every `is_send_out` value is `Yes` or `No`. `grep -c "valueBoolean = true" infra/compose/seed/views.json` in the worktree prints `0`.

### S3 · The seed check names a view that does not answer

- Given: the stack is up.
- When: `HFS_URL=http://localhost:5270 sh infra/compose/seed/load.sh --check-views` in the worktree, then the same command with `SEED_VIEWS_FILE` pointing to a copy of `views.json` in which `test_catalog` is renamed `zz_missing`.
- Then: the first ends with `seed: views answer: 7 of 7` and exit code 0; the second prints `seed: FAILED view zz_missing: observed 404, expected 200` and exits 1.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-bump-hfs-pin` | S | none | HFS 0.2.8 in Compose, the apphost, the integration test and the docs that name the pin |
| `02-retire-send-out-workaround` | S | `01-hfs-upgrade/01-bump-hfs-pin` | The original send-out expression in the package and the committed Bundle |
| `03-seed-checks-views` | S | `01-hfs-upgrade/02-retire-send-out-workaround` | The seed asks every view for its row count and fails by name |
