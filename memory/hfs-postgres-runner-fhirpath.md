---
name: hfs-postgres-runner-fhirpath
description: "HFS 0.2.5 on Postgres uses an in-DB SofRunner that rejects some FHIRPath (iif over an extension boolean, extension() shorthand) with a 500; Aspire runs HFS on SQLite so local dev never shows it; test views against the Postgres runner before a release"
metadata:
  node_type: memory
  type: project
  originSessionId: 0da485a7-6618-45cf-bcaa-26caa95e071b
  modified: 2026-10-31T02:08:19.733Z
---

HFS 0.2.5 with `HFS_STORAGE_BACKEND=postgres` (the hosted Compose stack) evaluates ViewDefinitions with the `postgres-indb` SofRunner, which translates FHIRPath to SQL. On 2026-10-31 (v0.1.4) it answered 500 "failed to prepare SQL" to every `$sql-run` touching `test_catalog` because of `iif(extension.where(url = '...').valueBoolean, 'Yes', 'No')`. Verified by probes on a local HFS 0.2.5 over Postgres:

- fails: `iif(extension.where(url = '...').valueBoolean, 'Yes', 'No')`, `iif(extension('...').valueBoolean, 'Yes', 'No')`
- works: `iif(extension.where(url = '...').valueBoolean = true, 'Yes', 'No')`, `iif(extension.where(url = '...' and valueBoolean = true).exists(), 'Yes', 'No')`, `extension.where(url = '...').valueBoolean` typed boolean, `iif(status = 'finished', 'Yes', 'No')`, SQL Libraries with `julianday` (they still run in embedded SQLite)
- a view over a resource type with zero resources (ActivityDefinition in TPAD) is fine: 200 with 0 rows

Aspire (`apphost/apphost.cs`) runs HFS on SQLite, which accepts all of these, so local development never shows the problem. In titration, a 5xx on one view's `count-rows` makes `ListViews` answer `hfs_unavailable` for the whole list.

**Why:** the deployed sandbox was unusable after a release that passed every local check.
**How to apply:** when a view changes, run its `$sql-run` against an HFS on Postgres (the Compose stack with `--profile seed`) before releasing; prefer comparisons and `exists()` to bare booleans in `iif`. Probe recipe: `docker run --rm --network titration_stack curlimages/curl:8.17.0 ... -H "X-Tenant-ID: northgate-health" --data-binary @Parameters.json http://hfs:8080/$sql-run` with an inline `sql-query` Library whose `relatedArtifact` names the view URL. See [[release-data-seed-executed]], [[hfs-repo]].
