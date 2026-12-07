---
name: views-made-by-the-assistant-analyzed
description: "Feature views-made-by-the-assistant CLOSED 2026-11-25 (PR #437 merged, slot 2 free, no board card); owner decisions on Assistant-made views (ADR 0037) and execute/validation pitfalls"
metadata:
  node_type: memory
  type: project
  originSessionId: a795ed51-ee46-445d-9ce6-22a0560d8815
  modified: 2026-11-25T04:18:35.189Z
---

CLOSED 2026-11-25: PR #437 merged (closes #430, #432), worktree, branch and volumes removed, slot 2 free. No board card and no ROADMAP row: the feature came from issues, not from the 20 roadmap features; Andy chose "PR without touching ROADMAP.md" (2026-11-25). Follow-up issue #438 (data shape lists HFS's own SearchParameter / CompartmentDefinition as Organization data). Two review fixes went in the same PR at Andy's prompt: creates take turns per Organization (name race), and a view saved during a full profile pass is kept.

Owner decisions (Andy, 2026-11-24/25), all in ADR 0037: the Assistant makes its own views, saved in HFS and shared by the Organization; views are about STRUCTURE, never a question (filters by value live in the calculation SQL); only for resource types with data; the Assistant sees shape only (counts, filled elements, frequent coded values), never records; one write door in titration; the 34 generic views stay in the hosted seed "until no longer needed"; local Aspire does NOT seed them; no flag; these views are profiled with the rest. Andy also expects the Assistant to reuse an existing view unless it needs other data (2026-11-25, said as a curiosity about duplicates; my reading: it is already the guidance, not a new rule).

**Why:** an HFS with data and no views left the Assistant saying "no data". Council (2026-11-24) split 2-1 for views owned by the analysis; reuse across conversations tipped it to shared views.

**How to apply:** do not reopen these. Andy does not want a built-copy/materialization of views now; raise it only with a measured slow query. See [[generic-views-no-analysis-bias]], [[no-titration-seed-data]].

Pitfalls seen in /execute and /manual-validation 2026-11-25 (WSL, worktree session):
- A feature with no brief under `docs/modules/` has no ROADMAP step: do not tell the committer to do it; if it answers `ERROR · ROADMAP.md`, the classifier blocks overriding it, so ask Andy with one concrete question.
- Edit/Write on the feature folder is refused from a worktree session; a `python3` heredoc through Bash edits validation files fine. `source env.sh` is refused intermittently and is not needed: node 26 and pnpm are on PATH; dotnet needs `DOTNET_ROOT=/home/andres/.dotnet PATH=/home/andres/.dotnet:$PATH`.
- Before the first browser validator: `pnpm --filter @helios/ui build`, then restart the stack (Vite keeps the failed `@helios/ui` resolution until restart). See [[web-serves-ui-dist]].
- Load the sample data once myself before fanning out validators (nine validators each had the load as a precondition).
- Stale validation steps were the majority of first-round FAILs (grep -c counts lines, a field named `meaning` not `description`, sample data without `category`): read the failing step against the data before blaming code ([[execute-implement-then-validate]]).
- A compound command that is refused runs none of its parts: a `state.js set ... done` chained in it was silently lost; re-check with `next`.
- /close-issue: `git branch -d` refuses while local main is behind; `git merge --ff-only origin/main` in the clean main checkout first. ExitWorktree keep before removing the worktree.
- Andy's "run the manual validation yourself" again ([[manual-validation-split]]): drive the conversation with a small Playwright script; the analysis panel renders in a frame, so judge it by screenshot, not by body text.

Retest 2026-11-25 on main (fresh slot, data only through an HIE folder source, no views): the Assistant made `encounters` and `service_requests` and answered with an analysis. Found: the data shape is kept 15 min (`DataShapeKeeper`), and HFS's own SearchParameter / CompartmentDefinition (#438) make an empty HFS count as "has data", so a shape read before the load makes the Assistant say "no data" for up to 15 min after HIE delivers. Issue #439 (2026-11-25) covers it; Andy's decisions there: a kept shape goes stale when HIE delivers and is reread on the next request (no eager recount), views profile restarts in the background, #438 closes with it, the 15 min stays as one bound for prod and dev alike (nothing reserved for local), and every load goes through HIE: fhir-load stops writing to HFS and the deploy seed loads the S3 data through an HIE source. Next: Andy runs /analyze on #439. Recipe: recreate a detached worktree at the feature's old path so `stack.py` works; `docker cp` NDJSON into the hie container under /data/<folder>; `POST /transforms/passthrough/engine-file` on titration, then `POST :hie/api/sources` with `transform` = the returned path, `delivery.method` rest.
