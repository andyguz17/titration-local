---
name: sql-run-timeout-root-cause
description: "2026-11-30 repro on TPAD v7 + HFS 0.2.11: the 30 s timeouts are a PostgreSQL nested-loop plan from row misestimates over JSON view CTEs, not I/O; measured fixes and the repro stack recipe"
metadata:
  node_type: memory
  type: project
  originSessionId: baf715f6-a76c-49d0-8695-62d96777038e
  modified: 2026-11-30T17:12:38.977Z
---

Reproduced 2026-11-30 on main (a67b2e41) + HFS 0.2.11 + TPAD v7 (2,843,550 resources) with the question "How many laboratory results arrive after the patient has been discharged?": three `titration_run_calculation` calls ended `Timed out after 30 s`.

**Cause (measured):** native `$sql-run` inlines each view as a CTE over `resources.data` JSON; PostgreSQL has no statistics for those expressions, estimated the Assistant's `labs` CTE (DISTINCT over a forEach view) at 1 row (real 618,586) and chose a nested loop that rescans Observation per row. Same statement: >600 s as planned, 9.0 s with `enable_nestloop=off`, 1.5 s over tables holding the views' columns (built in 0.4-2.1 s each, 196 MB). Answer 26,727 of 618,586.

**Also found:** HFS 0.2.11 refuses HIE's manifest (`http://hie:8090`) unless `HFS_BULK_SUBMIT_ALLOW_PRIVATE_NETWORKS=true` (the pin bump needs it); main's tool texts still say SQLite, so the Assistant wrote `julianday` (refused by HFS); calculations share the 30 s limit on main. On the 19M Synthea stack the cost is different: plain scan I/O (join 31 s direct, 1 s over column tables).

**Repro stack recipe:** Compose project `titration-tpad7-repro` (WEB_PORT 5480, images `:tpad7`), `--env-file` + override file kept outside the repo (HFS image 0.2.11, postgres `log_min_duration_statement`, `auto_explain`), seed with SEED_PREFIX/SEED_MANIFEST_URL of v7 and SEED_EXPECTED_PATIENTS=13542; load 54 min + reindex ~29 min. Bind mounts from the scratchpad are unreadable in containers: pipe files through stdin.

Related: [[hfs-native-sql-run-analyzed]], [[hfs-view-reads-planning]], [[hfs-pg-statement-timeout]].

**2026-12-01, hfs#3272 measured (Steve's stored view tables, unreleased):** Compose project `titration-pr498-bench` (WEB_PORT 5580, HFS on 127.0.0.1:5581, postgres 5582, images `:pr498`, `hfs:pr3272` built from worktree `/home/andres/src/hfs-wt-3272`), scripts and results in that session's scratchpad `bench/`. TPAD v7 on 0.2.11: two of the six playbook calculations and the Assistant's statement time out at 300 s; with the PR all finish in 5-11 s (statement 1.8 s), simple view reads 1.2-2.4 s -> 0.02-0.04 s, one Observation write 3.3 -> 6.8 ms, tables built in 29 s, 538 MB. Artifact: https://claude.ai/artifact/Q4Z54Ap5mGZGipxvZLw453.

**How to apply next time:** every HFS restart after a bulk load reruns the full deferred search reindex (24 min on v7) and ruins timings: wait for `reindex job finished` in the HFS log before measuring. A load through HIE needs ~12 GB of RAM for v7; a direct `$bulk-submit` with the S3 manifest loads it in 11 min with no HIE. A release cargo build plus image builds on dev-worker3 got another stack's HIE OOM-killed: check free memory first. Never `pkill -f` a pattern that also matches the shell running it.
