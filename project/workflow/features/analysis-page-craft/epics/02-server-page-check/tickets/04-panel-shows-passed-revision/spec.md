# Ticket 04 · The panel shows the revision that passed, told by the server

Feature: `analysis-page-craft` · Epic: `02-server-page-check` · Size: M · Depends on: `02-server-page-check/03-assistant-drives-renderer`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `.agents/skills/ui/SKILL.md`, `docs/design/modules/02-analysis/brief.md` (A1, A3)
- `docs/decisions/0018-assistant-contract.md` (events of a turn)
- `apps/web/src/stores/page-checks.ts`, `apps/web/src/pages/conversation/PageChecks.tsx`, `ShownPageFrame.tsx`, `shownPage.ts`, `AnalysisPageFrame.tsx`, `checkAnalysisPage.ts`
- `services/assistant/src/conversation/infrastructure/strands-event-mapper.ts` (`pageCheckEvent`)

## Requirement

The step of a turn that reports a page check names the analysis, the revision and whether it passed. The web panel keeps showing the page the person had until a revision passes and then shows that revision, from what the server says. The hidden check frame, the client tool and the verdicts kept only in the tab's memory are removed. After a reload the panel shows the newest revision that passed.

## Acceptance

Observable statements; the validator checks them from the outside.

1. While the Assistant fixes a failing revision the panel shows the earlier page (or "The Assistant is writing the page" when there is none), never the failing one.
2. When a revision passes the panel shows it without a reload.
3. Reloading the page during a turn shows the newest passed revision, not the latest written one.
4. The web has no hidden frame for checks and offers no `check_analysis_page` tool.
5. The trace line "Checking the page…" still shows while a check runs.

## Constraints

- Copy unchanged; no new control.
- The contract change is written in `services/assistant/README.md` and the OpenAPI or event schema the web reads, in the same change.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change to the marks of what is new (epic 07).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
