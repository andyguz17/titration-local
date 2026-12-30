---
name: analysis-page-craft-analyzed
description: "analysis-page-craft: epic 07 fixed a third time 2026-12-08, validated and live-checked, PR #539 CI green; next Andy merges then /close-issue; block rules and pitfalls in the file"
metadata:
  node_type: memory
  type: project
  originSessionId: 08d42589-cd46-45ca-b127-2b997b6a4a5f
  modified: 2026-12-08T14:25:38.929Z
---

CLOSED 2026-12-08 with /close-issue: PR #539 merged, epic 07 manually validated by me (pass), stack purged, worktree and branch removed, slot 6 free, #533 closed, card Done; follow-up #538 open; no ROADMAP row by Andy's choice. Close pitfalls repeated: ExitWorktree keep first, root-owned `apphost/hie/samples/*/processed` blocks `worktree remove` (throwaway alpine container), `branch -d` needs local main fast-forwarded.

Feature `analysis-page-craft` (issue #533, slot 6, 9 epics / 27 tickets), analyzed 2026-12-07, executed 2026-12-07/08: PR #539 open with CI green, stack down and slot pristine. Manual validation run by me on 2026-12-08: epics 01-06, 08, 09 pass; 07-new-mark FAIL by Andy's choice (page's own CSS reaches the mark's hover bar: giant check in Seen; mark on the page's <style> block; marks on blocks that look identical after a source-only change; one drawing split in two marks). Next: `/execute analysis-page-craft` to fix epic 07, then manual validation of 07 only, Andy merges, `/close-issue`.

2026-12-08 fix run of epic 07 done: commits 0d9c318a, f8400d7f, ed7cdb45 pushed, both tickets validated, CI green on PR #539, slot 6 pristine. Rules I set by logic (told Andy, he did not object yet): `<style>` is no block; a plain element is one block (only Fragment/capitalised components group); a top-level `const` a block reads is replaced by what it is bound to before the fingerprint, so where a value comes from is no difference. Known limits: a style-only change marks nothing; pages written as an arrow-function component keep names as written. Next: `/manual-validation analysis-page-craft` for epic 07 only.
2026-12-08 second manual validation of epic 07 failed (whole page one block under a lone wrapper, mark off-screen), then a third fix run: commits c9102e0e, c46cc614, 4e3a407c pushed, both tickets validated, CI green on PR #539 (head 4e3a407c), slot 6 pristine. I also ran the epic's three scenarios live and they hold. Block rules now, set by my logic (told Andy): `<style>` is no block; lone wrappers (div > main) are descended through; a kit `Part` is one block; Fragment, StatRow and own components that hold only elements give one block per child; a mark without a left gutter is drawn inside its block. Known small thing: the hover bar of the first block sits 2 px above the frame's top edge (legible). Next: Andy decides whether he wants to look at epic 07 himself, then merges, then `/close-issue`.
Live-check pitfalls: the mark's orb pulses, so Playwright `hover` never finds it stable: move the real mouse with `browser_run_code_unsafe` (`page.mouse.move` to the iframe box plus the orb's rect); `focus()`/`click()` scroll the frame and hide the bar; marks compare to the previous version only.
Pitfalls: WebKit `test:frame` cannot run on this machine (missing system libs): validators use `--project=chromium`; Edit on the feature folder is refused from the worktree session, so new constraints go in the implementer prompt; a grit-facts approach made the Biome lint 4x slower, bindings are read from the formatted source instead.

Andy's decisions in the manual validation (2026-12-08): epic 02 passes although S1 (turn survives a closed tab) and S3 (timing on the dev stack: 624 ms to 3.9 s, grep points at stack.log) do not hold as written: both scenarios are stale, the turn stopping with the tab and the built-web timing were already accepted. Epic 05 passes with the modest page a plain question gets (22 s, no reference read); no issue wanted.

Manual validation pitfalls: the workflow folder is only in the main checkout (`/home/andres/Helios/titration/.claude/workflow/...`, absolute paths from the worktree); Playwright screenshots only inside `.playwright-mcp/`; the service needs headers `x-organization-id: northgate-health` and `x-user-id: maya`; conversations are read at `http://localhost:<assistant>/conversations/<id>`; skeletons render inside the frame (`[data-slot=skeleton]`, catch them with an init script).

Andy's decisions during /execute (2026-12-08):
- Page check with a picture: one warm check page per slot (ADR 0042 amended), judged on the built web. Accepted result: 217 ms for 2 picture tiles, 283 ms for 3, against the 250.5 ms baseline; follow-up issue #538 (pending row 290).
- A turn still stops when its stream closes (ADR 0018); surviving a closed tab was left as an open product question, not decided.

Left for Andy: add the required check name `image (page-renderer)` to branch protection if checks are listed by name; `stack.py` needs an optional shift rule for the renderer's host port 3001 (`port: 3001,` in apphost.cs); opening an analysis from the Library page was not checked live after the merge of main.

**Why:** these are the facts the next session (manual validation, close-issue) cannot read from the repo.

**How to apply:** pitfalls of this run worth repeating in any /execute:
- Never fan out validators that each run whole suites: 17 at once gave timeouts and port 4317 collisions (`test:frame` has a fixed port). Run every suite once, alone, save the outputs, and let validators judge suite steps from them; see [[execute-implement-then-validate]].
- A validator that runs a build invalidates the dev stack's Vite cache (504 "Outdated Optimize Dep"): forbid builds, warm the Conversation page with one browser first.
- A session inside the worktree cannot write the feature folder or `stack.py` (file-guard and worktree isolation): corrections to stale validation steps go in the validator's prompt; Andy copies files with `!`.
- Validators cannot write scripts with heredocs; reuse existing `.playwright-mcp/*.mjs` or curl.
- The assistant's telemetry lines are in `apphost/.aspire/telemetry/assistant.jsonl`, not in `stack.log`.
- WebKit does not launch on dev-worker3; run it through the `playwright:v<version>-noble` image as a remote browser server.
- A fresh slot has no FHIR data: `pnpm --filter @titration/fhir-load load --hie http://localhost:<hie port>`.
- Merge origin/main again right before the PR: it moved 25 commits during validation.
