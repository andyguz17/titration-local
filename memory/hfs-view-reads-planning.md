---
name: hfs-view-reads-planning
description: "State of the HFS/Titration planning on $sql-run performance (2026-11-26) - Steve's PR hfs#2958, council verdict, Andy's reframing that only the Assistant's exploration must be fast"
metadata:
  node_type: memory
  type: project
  originSessionId: ff9a6bcf-fc2e-4a69-acd8-a375afd494b2
  modified: 2026-11-26T17:24:03.220Z
---

Planning state on 2026-11-26, nothing built, no issue filed in HFS, no code touched.

**Facts**
- HeliosSoftware/hfs#2958 (Steve, merged 2026-11-26, commit 93ca017e4, not in a release; latest is v0.2.10): `$sql-run` of sql-query/sql-view Libraries becomes one read-only statement in the primary database (views as CTEs) on SQLite and PostgreSQL. No per-request SQLite copy, no per-view row cap; still scans every resource of the view's type.
- Breaking for us: on Compose (PostgreSQL) bare `application/sql` runs as PostgreSQL. Owed whatever else is decided: `ProfileSqlOf` (`DataProfiler.cs`) compares typed columns with `''`, `services/mcp/Hfs/HfsTools.cs` says "SQLite dialect", ADR 0023 point 4 and ADR 0031 decision 1 name SQLite, Aspire's HFS runs SQLite so local would hide it. Not yet run against the new HFS.
- Numbers: the 21-25 s reads were HFS 0.2.8; on 0.2.10 the slowest is 4.29 s (`observations`, 678,904 rows, TPAD v5, `infra/compose/README.md`).
- Kept in memory for 15 min (`Analyses__DataProfileMinutes`): the data profile (rows, DataAsOf, filled % and distinct per column, date bounds) and the data shape (count per resource type). No rows.
- No generic views load anywhere any more (ADR 0037 amendment 2026-11-25): an Organization starts with no views and the Assistant makes them.

**Council** (file `.claude/workflow/council/2026-11-26-hfs-view-reads-at-scale.md`): target = persisted view tables in HFS, opt-in per view under a server switch, async maintenance from a commit-ordered feed with a per-view watermark, scan as fallback only for a view with no table yet; measure #2958 before filing; keeper stays with an ADR. No ADR drafted. Side ask: reopen hfs#381 (tenant isolation in the database). Steve floated Redis as the cache; my reading: Redis runs no SQL, so it only fits small repeated answers. A columnar store is the usual answer for whole-data aggregates; the council did not weigh it.

**Andy's reframing (2026-11-26), which narrows all of the above**
- The Assistant never loads millions of rows: it explores what data exists and its structure, then writes a small bounded SQL (5 to 500 rows) only to check the query works. What must be fast is that exploration.
- The real, possibly huge reads are in the script the Assistant writes, which runs outside the Assistant in an Analysis page (charts, counts) and can take longer.
- A view is made when the Assistant sees a good path during exploration; the script then uses it.
- He suspects persisted views or an HFS analytics extension may be for use cases that will not happen. My interpretation: the council verdict answers the page/run side, so it is deferred, not the next step.

**Agreed with Andy later the same day (issues not opened yet; he wants consensus first)**
- No Redis: kept shape/profile go to Titration's PostgreSQL only when Titration runs more than one instance.
- Resource shape stays 200 resources, generic (no domain filter), but mixed across sources instead of the 200 most recent.
- `titration_run_calculation` result for the Assistant: add per-column summary computed in code from the stored result; no paging, no raising the 50 rows blindly.
- Subagents for mechanical reading: no. Research subagents for complex tasks: a post-MVP issue to analyze.
- Steve said the HFS release with #2958 goes out Sunday 2026-11-29; first measurement is creating a view on the largest type (the one-row test read in `CreateViewHandler` removes the view if it times out).
- The iterative loop already exists (write_calculation / run_calculation, 60 s wait, stored results). Runs share the same `$sql-run` path and 30 s limits as the Assistant.

- Sizing from Andy: a small database of 10,000 patients is about 20M resources; scale decisions start there. Mitigations go in stages, each measured and documented, with post-MVP issues for the faster-analytics steps (sampling, analytic engine).
- Resource shape: Andy questions dropping values at all ("we only want the structure; SQL reveals the data later anyway"). My proposal: richer structure (value types, closed-code values such as status, date/number ranges, extensions by url, reference targets), still no names, identifiers or free text; the ADR 0014 point 7 disclosure check stays a separate pending decision.

- Issues opened 2026-11-26 as Andy asked, two only: titration#460 (everything Titration needs now: upgrade and PostgreSQL dialect, measure on ~20M, calculations past 30 s, safe create-view, richer shape from a mixed sample, per-column summary) and titration#461 (post-MVP proposals, each opened by a measured number). Not on the feature board, no ROADMAP row.

**How to apply:** when this topic comes back, start from the reframing: optimize the Assistant's exploration first (bounded reads, samples, checking a query without data), measure #2958 for those reads, and treat persisted/columnar views as a later option for runs. Related: [[hfs-repo]], [[hfs-upgrade-and-view-failures-analyzed]], [[hfs-pg-statement-timeout]], [[views-made-by-the-assistant-analyzed]], [[no-magic-number-caps]], [[assistant-judgement-not-scripted]].
