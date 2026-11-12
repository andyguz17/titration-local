---
name: release-data-seed-executed
description: "release-data-seed executed 2026-10-30 (PR #78 merged) and released as v0.1.4 on 2026-10-31 (seed ran on the server in 6 min, 3,045 patients); HFS 0.2.5 needs HFS_BULK_SUBMIT_OUTPUT_DIR; full TPAD load ~45 min locally"
metadata:
  node_type: memory
  type: project
  originSessionId: 0da485a7-6618-45cf-bcaa-26caa95e071b
  modified: 2026-10-30T21:37:30.310Z
---

`release-data-seed` executed on 2026-10-30: 3 epics, 8 tickets, all validated, PR #78 merged the same day. Released as v0.1.4 on 2026-10-31 after PR #79 (runtimes job lacked HIE_DB_PASSWORD, v0.1.3 failed before deploying) and PR #81 (flaky DatabaseSourceProvisioningPersistenceTests, issue #80) and a green rehearsal. The deploy seeded HFS on the server in 370 s (3,045 patients, 1,511,579 resources) and the site answered 200. Andy considers the local validation enough; `/manual-validation` was not run. v0.1.4 shipped a broken views list (test_catalog 500 on HFS's Postgres runner, see [[hfs-postgres-runner-fhirpath]]); PR #83 fixed the column and v0.1.5 (2026-10-31) deployed it: all seven views answer, test_catalog has 0 rows because TPAD has no ActivityDefinition, v_pending_at_discharge 9,547 rows, the views list takes about 10 s (counts over 656k Observations). Open: #82 (one broken view must not 503 the list), a CI check running every view against HFS on Postgres, Steve's HFS translator fix. The failed tag v0.1.3 is still on the remote for Andy to delete. Worktrees release-data-seed, release-runtimes-hie and provisioning-flake can be removed.

Facts learned while executing, not written in the repo as rules:
- HFS 0.2.5 never finishes a `$bulk-submit` status unless `HFS_BULK_SUBMIT_OUTPUT_DIR` points at a writable path on its data volume (`/data/submit`); Compose now sets it and has a fourth volume `hfs-data`.
- The full TPAD v3 load (24 files, 1.5M resources) took 40 to 46 minutes on Andy's dev box; the deploy job timeout is 180 minutes.
- Web vitest 5 s timeouts fail at random on Windows even on `main` (issue #65 family); compare with `main` before blaming a branch.
- Validation files: no `/tmp` on Windows (use a relative folder), `MSYS_NO_PATHCONV=1` on docker `-v` lines, `pnpm ... test --reporter=verbose` without `--` to list test names.

**Why:** the next session validates the deploy for real and will hit the same HFS and timing facts.
**How to apply:** when writing or running seed validations, set the env var and budget an hour for the load. See [[local-delivery-workflow]], [[tests-deterministic-platform]], [[validation-file-pitfalls]].
