---
name: hfs-pg-statement-timeout
description: "HFS on Postgres has a fourth 30 s limit, HFS_PG_STATEMENT_TIMEOUT_MS, that answers 500 (SQLSTATE 57014) whatever HFS_REQUEST_TIMEOUT and HFS_SOF_SQLQUERY_TIMEOUT_SECS say"
metadata:
  node_type: memory
  type: reference
  originSessionId: 0c95130d-2244-4e38-a838-8a541fe869ac
  modified: 2026-11-13T16:56:51.775Z
---

HFS 0.2.8 on Postgres cancels any statement at 30 s through its own `HFS_PG_STATEMENT_TIMEOUT_MS` (found in the binary's strings, 2026-11-13). Raising `HFS_REQUEST_TIMEOUT`, `HFS_SOF_SQLQUERY_TIMEOUT_SECS` and `HFS_SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD` is not enough: a slow view then answers 500 "internal error" at 30.0 s, and the HFS log says `canceling statement due to statement timeout`. With `HFS_PG_STATEMENT_TIMEOUT_MS=300000`, `provenance_targets` of TPAD v5 (1,526,832 rows) answers in 58 s on dev-worker3.

Measured on dev-worker3 (Compose, TPAD v5, PR #242): full seed load 8 min; count(*) document_references 12 s, diagnostic_reports 8 s, observations 4 s; data profile of the 34 views 67 s (MCP's upstream timeout is 30 s).

The feature epic files (`.claude/workflow/features/<slug>/`) exist only on the machine that ran /analyze; on another machine, validate on a Compose project of its own (`docker compose -p titration-<tag>`, WEB_PORT off 80) from a worktree of the branch.

Related: [[hfs-postgres-runner-fhirpath]], [[workflow-slots-and-cleanup]].
