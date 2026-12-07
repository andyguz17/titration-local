---
name: hfs-repo
description: Where HFS (the Helios FHIR Server) lives and what it offers Titration; the proxy rule web → titration → HFS
metadata:
  node_type: memory
  type: reference
  originSessionId: ff9a6bcf-fc2e-4a69-acd8-a375afd494b2
  modified: 2026-11-26T16:22:26.167Z
---

HFS is a separate repo at `F:\Helios\hfs` (Rust, Axum, v0.2.1, image `ghcr.io/heliossoftware/hfs`; local main was at 2026-09-17 on 2026-10-22 and Andy keeps it up to date himself). It implements SQL-on-FHIR: ViewDefinitions as resources, `sql-view`/`sql-query` Libraries, `POST /$sql-run` with `:name` parameters, NDJSON/JSON/CSV out; dialect SQLite in memory whatever the storage backend; no persisted views, no "data as of", no sample data, no OpenAPI; Organization via `X-Tenant-ID`; auth off by default.

**Why:** Andy's rule (2026-10-22): Titration web never talks to HFS; `services/titration` is the bridge (adapter `IAnalysisDataSource`). The same pattern applies to the future external Python execution service: today's container runner (ADR 0017) sits behind `IAnalysisCompute` and will be swapped by changing the adapter. HFS is a private dependency without authentication for now (ADR 0019 amends ADR 0014 item 3).

**How to apply:** never propose loading data from the product; test data goes in through the dev-only CLI `packages/fhir-load` (Sources → Transforms → HFS is the real path). Block SQL is written in HFS's dialect. See [[local-delivery-workflow]] and [[titration-product-principles]].

Confirmed 2026-10-28 against the HFS book (`book/src/ch06-sql-on-fhir.md`): ViewDefinitions compile to the storage backend (SQLite or PostgreSQL, natively supported); SQL Query / SQL View Libraries always run in an embedded SQLite created per request. So HFS on PostgreSQL is safe for Titration's analyses; the Compose stack (feature `ci-release-compose`) runs HFS 0.2.5 with `HFS_STORAGE_BACKEND=postgres` in its own database. Public images: `ghcr.io/heliossoftware/hfs` (0.2.5, 0.2.6 exist); the hfs image has no curl (healthcheck via bash /dev/tcp or the binary). Do not re-doubt the dialect point: Andy corrected me once.

Changes with hfs#2958 (merged 2026-11-26, after v0.2.10, unreleased): on SQLite and PostgreSQL the Library's SQL runs in the primary database, so on PostgreSQL it is PostgreSQL dialect; the embedded SQLite stays only for MongoDB and S3. True for the version we run until we upgrade. See [[hfs-view-reads-planning]].
