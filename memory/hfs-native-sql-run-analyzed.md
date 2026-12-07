---
name: hfs-native-sql-run-analyzed
description: "Feature hfs-native-sql-run (issue #460): PR #498 MERGED 2026-12-01 (HFS 0.2.11, one PostgreSQL dialect), #491 closed; #460 still open (20M measurement owed); next is the pin bump when hfs#3272 is released; run pitfalls"
metadata:
  node_type: memory
  type: project
  originSessionId: f23aaac5-eef2-454b-9caf-bd5bf0b120d5
  modified: 2026-11-26T21:59:30.277Z
---

`/execute hfs-native-sql-run` ran 2026-11-26 (slot 2, worktree `.claude/worktrees/hfs-native-sql-run`, branch `feat/hfs-native-sql-run`, not pushed, no PR). Epics 01-04 (11 tickets) implemented and validated against `hfs:local`. Left: 05/01 (pin) waits for an HFS release after v0.2.10 (Andy expects it 2026-11-29); 05/02 point 1 (seed `SEED_KIND=manifest`, `HFS_IMAGE` override) is committed, points 2-5 (measurement) wait for the load on the Compose project `titration-hfs-native-sql-run` (WEB_PORT 5380, images tagged `hfsnsr`, `.env` in the worktree's `infra/compose`, git-ignored). ADR 0038 taken by this branch; migration 039.

Andy's briefing decisions: one feature, one PR; build as if the HFS fix were released; calculations get their own long limit, interactive reads stay 30 s; closed-list values only for elements FHIR declares `code`.

**2026-11-30:** Andy asked to push it and test with the new version. Merged origin/main (19 conflicts; ADR renumbered 0038 -> 0039, migration 039 -> 043), TPAD playbook SQL moved to PostgreSQL (text taken from #491, playbook 1.2.0), Compose pinned to hfs:0.2.11, PR #498 opened. Tests: Titration 2,343 and MCP 122 green; slot 2 Aspire stack on 0.2.11 validated by hand. Open: #491 (Gordex2014, configurable sqlite/postgres dialect) solves the same upgrade the other way, 25 files overlap, Andy decides which merges; 05/02 measurement at 20M not done, so #460 stays open. Backup tag `backup/hfs-native-sql-run-pre-merge`.

**2026-11-30, later:** Andy asked to align #498 with Álvaro's #491 (GitHub login Gordex2014) so one PR remains. Adopted in commit e31fe538, each point measured on a live HFS 0.2.11 through `$sql-run`: view columns are text for date/dateTime/instant, bigint, boolean, numeric; parameters numeric or text; PostgreSQL lexing (E'', dollar quotes, nested comments) in SqlLexing and MCP SelectGuard; PG log suppression (hfs role, GRANT SET to titration); leaked test hosts. Not taken, written in ADR 0039: the isolated `titration_sql_check` database (left for Andy) and the array/interval result allowlist (HFS refuses them itself). #491 not closed or commented by me; #493 (smunini) is stacked on it and needs a rebase.

**2026-12-01:** Andy merged #498 (a0db1d2f); I closed #491 at his word with a comment on what was taken. #493 (smunini) still targets `fix/hfs-0.2.11-compose` and needs a rebase onto main. Issue #460 stays open. When hfs#3272 ships, only the pin moves (compose.yaml, apphost.cs `Hfs:ImageTag`, TestHfs.cs, compose README line); measured in [[sql-run-timeout-root-cause]]. Worktree and Compose project `titration-pr498-bench` (port 5580) were left for Andy to decide.

**Pitfalls found (how to apply next time):**
- HFS 0.2.11 refuses `pg_typeof`, qualified table names and array/interval results in `$sql-run`; probe a column's type by an operator only that type has. A test class that starts a host per test without disposing it runs PostgreSQL out of its 100 connections (SQLSTATE 53300 shows as database_unavailable 503).
- `stack.py preflight` (and `up`) kills build/test processes it sees as orphans, including a `dotnet test` I had running in the background: never run it while a suite runs.
- After a merge that renumbers a migration the slot's old volume makes the product database "unavailable": `down --purge` before `up`. `up` without `--no-wait` waits 30 min for the retired `ingest` port; use `--no-wait` and poll titration `/health`.
- HFS's `Dockerfile` does not compile: it wants a prebuilt binary. `cargo build --release -p helios-hfs --features postgres`, then stage `target/release/hfs` + `data/` in an empty context and `docker build --build-arg BINARY_NAME=hfs -f <hfs>/Dockerfile <context>`.
- From a worktree session the file-guard blocks every write outside the worktree (feature folder included: no `seed.log`, no edits to `validation.md`); pass corrections to validators in their prompt.
- Under Aspire the slot's ports are proxied: `docker ps | grep <port>` finds nothing. Slot containers: `docker ps -q --filter ancestor=hfs:local --filter name=^hfs-` and `--filter name=^postgres-`.
- `validation-common.md` load recipe is stale: the sample loads with `pnpm --filter @titration/fhir-load load --hie http://localhost:<hie port>` (5371 on slot 2), after `generate`.
- Parallel validators each running `dotnet test` in the same worktree give false reds; so does a full suite while the 19M load runs (HFS test container misses its 80 s start). Rerun alone before calling it a failure.
- PostgreSQL facts that bit: no statistics right after a load (count by source tag hit HFS's 30 s limit until `analyze`); unnamed aggregates are named after their function, and HFS keys JSON rows by name, so same-named outputs overwrite each other.
- `stack.py down` leaves the Compose project alone (checked).

Related: [[hfs-view-reads-planning]], [[workflow-slots-and-cleanup]], [[execute-implement-then-validate]], [[worktree-session-env-prefix]].
