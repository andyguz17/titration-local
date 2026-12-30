# Ticket 03 · The assistant service checks each revision in the renderer

Feature: `analysis-page-craft` · Epic: `02-server-page-check` · Size: L · Depends on: `02-server-page-check/02-renderer-container`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`
- `services/assistant/src/conversation/infrastructure/page-check.ts` and `page-check.spec.ts` (`CheckedWrite`, `KeptWrite`, `AbsentWrite`, `closedWriteResult`, `withCheck`, `nextStepOf`, `MAX_FIXES`), `client-tools.ts`, `answer-gate.ts`, `strands-assistant-harness.ts`
- `apps/web/src/pages/conversation/checkAnalysisPage.ts` (what a check is: revision read, frame settled, parts, 60 s), `apps/web/src/artifact-frame/` (`messages.ts`, `frame/`), `apps/web/frame-test/harness.tsx` and `frame-test/page-check.spec.ts` (the same check run headless, with routed calculation endpoints)
- `services/assistant/src/conversation/infrastructure/titration-conversation-analyses.ts` (how the service calls titration with the turn's identity headers)
- `apps/web/vite.artifact-frame.ts` (`artifactFramePolicy`), `apps/web/Caddyfile`

## Requirement

After every write of an analysis the turn makes (`titration_write_page`, `titration_edit_page`, a calculation write once the page exists, a playbook's analysis created), the assistant service renders that revision in the `page-renderer` and builds today's `PageCheck` from it, inside the same tool call. The turn is not paused and nothing is asked of the person's tab.

The renderer opens a host page that holds the same frame and the same check code the web uses, under the frame's policy. The assistant answers the browser's requests: the frame's own assets, and the calculation result endpoints of that analysis with the turn's Organization and person. Every other request is aborted. Each check runs in a fresh browser context, with a 60 s deadline after which the context is closed, in a bounded number of slots.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A turn that writes an analysis ends with its answer while no browser tab is open on the Conversation (the turn is started and read through the assistant's HTTP API alone).
2. The model receives the same `check` and `next` fields as before for a page that shows, a page that does not compile, a calculation that failed and a part with an error; `MAX_FIXES` and the held answer behave as before.
3. The stream of the turn carries no `client-tool` pause for a page check; `check_analysis_page` is not offered or called.
4. With the renderer stopped, or all slots busy for 60 s, the write answers "not checked" by the existing wording and the turn goes on; the Assistant says the page was not checked.
5. A page that never settles is reported as hung after the deadline and its browser context is gone.
6. A request from page code to any path other than the frame's assets and that analysis's calculation results is aborted; a test proves it for `/api/titration/analyses`, `/api/assistant/` and an absolute URL.
7. The code that existed only for the pause (`KeptWrite`, `AbsentWrite`, `closedWriteResult`, the waiting-turn closer for page checks) is removed with its tests.

## Constraints

- One renderer: the frame and check code are the web's own files, served to the renderer; do not copy them into the assistant service.
- Errors still cross as a kind and a line, never as values (ADR 0035 point 4).
- The Playwright client version is the lockfile's; the renderer and the client match.
- No row, value or page source in a log or trace; log the analysis id, revision, duration and outcome.
- The system prompt stays identical on every turn (ADR 0020).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Taking a screenshot (epic 04).
- New kinds of problems (epic 03).
- The web panel's knowledge of passed revisions (ticket 04).
- Checking a page with no turn (a playbook copied at install).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
