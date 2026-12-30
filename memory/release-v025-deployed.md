---
name: release-v025-deployed
description: v0.2.5 deployed 2026-12-10 on f0471997 (PR #559 playbook versions + #560 test fixes); first rehearsal red on two load-sensitive tests
metadata:
  type: project
---

v0.2.5 was tagged on `f0471997` and deployed green on 2026-12-10 (run 48471839537; seed 516 s, 24 of 24, 13690 patients; `/health` answers version 0.2.5). Andy confirmed the patch bump again.

- The first rehearsal (on `f47a7cff`) was red in `verify` although PR #559's CI was green: `piece.test.tsx` left React roots mounted (Vitest "window is not defined" unhandled errors with every test passing) and `RunsDatabase` opened its own connections with a 1 s connect bound. Fixed in PR #560. A green PR check does not prove `verify`: load-sensitive tests show up only there.
- A web test that mounts a root through `createPageView` must clear it in `afterEach` inside `act`.
- Version probe after a deploy: `https://titration.heliossoftware.com/health` (JSON with `version`); `/api/health` answers the web page.
- The install smoke was not run (no Docker host named for it).

Related: [[release-v024-deployed]], [[no-release-until-pipelines-verified]], [[playbook-versions-and-fixes-analyzed]].
