---
name: loads-through-hie-analyzed
description: "Feature loads-through-hie analyzed 2026-11-25 (issue #439, slot 2, 3 epics / 9 tickets, one PR closing #439 and #438); Andy's decisions: every load through HIE, no views loaded in any stack, kept shape stale on HIE delivery"
metadata:
  node_type: memory
  type: project
  originSessionId: 2cad5048-c948-41bc-b578-045c2f403d4d
  modified: 2026-11-26T00:20:43.798Z
---

Analyzed 2026-11-25 from issue #439 after a retest of [[views-made-by-the-assistant-analyzed]] showed the Assistant saying "no data" for up to 15 min after an HIE load. Folder `.claude/workflow/features/loads-through-hie`, worktree `.claude/worktrees/loads-through-hie`, branch `feat/loads-through-hie`, slot 2. Next: `/execute loads-through-hie`.

Owner decisions (Andy, 2026-11-25):
- Every load of hospital data goes through HIE, in development and in the deploy; nothing reserved for local ("antes teníamos el servicio de load en local porque no teníamos HIE"). `fhir-load load` creates an HIE folder source; the deploy seed creates an HIE S3 source for TPAD.
- No stack loads the 34 generic views any more ("al final ya no habrá views cargadas, el agente debe explorar"); the definitions stay in fhir-load as test material only. This ends ADR 0037 point 8 and changes [[generic-views-no-analysis-bias]] (the views are no longer seeded at all).
- A kept shape is read again on the next request after HIE received data, never eagerly on each delivery; the 15 min stays as one bound everywhere.
- Hidden as "not the Organization's data": FHIR's ten conformance types; terminology stays visible.
- One PR for everything (his choice over my two-PR recommendation); the seed source stays visible as "TPAD synthetic data" with no expected arrival.

**Why:** loading data and guessing 15 minutes is not acceptable; one path for data in every environment.

**How to apply:** do not propose loading views or writing to HFS directly in any later feature or validation; load samples with `fhir-load load` through HIE. In /execute, epic 03 is proven by me on a local Compose stack (project `lth`, web 8380) against the real bucket with the slot's Aspire stack down; report the seed duration, the Assistant's time on TPAD without views and the shape count time (above 2 s goes back to Andy). No ROADMAP row: tell the committer to skip that step.

Executed 2026-11-25: PR #440 open, CI green, 9/9 validated, slot 2 pristine, `lth` stack removed. Next: `/manual-validation loads-through-hie`, then Andy merges. Measured on TPAD v5: seed through HIE 1001 s; data shape 0.68 s cold / 0.6 s kept (HIE's source list alone 0.56 s); Assistant answered in 24 s without views.

CLOSED 2026-11-26 with /close-issue: PR #440 merged 2026-11-25, manual validation 3/3 pass, stack purged, worktree and branch removed, slot 2 free, issues #439 and #438 closed, no card and no ROADMAP row (as the brief says).

Manual validation timings (each question in a fresh browser, no views beforehand): local sample 16-24 s with a new view, 13-15 s repeated; TPAD v5 on Compose 21-27 s with a new view, 12-18 s repeated. The first question after a load is not slower than any other that needs a new view. In the dev stack a Vite "optimized dependencies changed, reloading" right after start reloads the page and stops the running turn: warm the page once before timing.

Close pitfall: the HIE container leaves root-owned `processed` folders under `apphost/hie/samples/*`, so `git worktree remove` deregisters the worktree and then fails with "Permission denied", leaving the folder. Remove those folders with a throwaway container (`docker run --rm -v <samples>:/s alpine sh -c 'rm -rf /s/*/processed'`), then delete the folder and `git worktree prune`.

Execute pitfalls: the file-guard blocks deleting `infra/compose/.env` (Andy removes it with `!`); the feature folder is not editable from the worktree session, so a stale validation step is corrected in the validator's prompt; build `@helios/ui` BEFORE `stack.py up` (Vite caches the failed import and needs a stack restart); a committer told only "the fix is X" may read the diff backwards and try to discard it, so say which side is the fix; an implementer silent for 30+ min with no diff is stopped and relaunched. Open observations for Andy: HIE's `sent` showed 3 once and 5 once for the same two-file delivery; "Northgate sample" shows a LAST ALERT silence row although it has no expected arrival.

Facts verified: HIE 0.3.0 lists the TPAD v5 prefix anonymously (`anonymous: true`, region us-east-1, 24 objects). A throwaway HIE runs with `docker run -e HIE_CONFIG=/hie/hie.yaml -v apphost/hie/hie.yaml:/hie/hie.yaml:ro ghcr.io/heliossoftware/hie:0.3.0` and answers `POST /api/sources/test` without HFS.
