# Ticket 01 · Describe it page

Feature: `analysis-plans` · Epic: `03-describe-it` · Size: M · Depends on: `01-documents/04-attach-row-and-web-upload`, `02-plan-in-the-service/02-plan-with-steps-and-progress`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decisions 2, 10; the fixed points)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md` "Walkthrough and why" point 2; `docs/design/mockups/analysis/Create-Describe.dc.html` (every text of the right column)
- `apps/web/src/pages/analyses/NewAnalysis.tsx`, `NewAnalysisList.tsx`, `TemplateDetail.tsx`, `DataDetail.tsx`, `SetItUpForm.tsx`, `new-analysis.ts` (PERIODS, SERVICE_LINES), `NewAnalysis.test.tsx`
- `apps/web/src/stores/assistant.ts` (`askHere`, `startAsking`), `apps/web/src/shell/AssistantDock.tsx`, `apps/web/src/shell/permissions.ts`, `apps/web/src/app.config.ts` (`VITE_ASSISTANT_ENABLED`), `apps/web/src/shell/routeParams.ts` (`useQueryParam`)
- `apps/web/src/services/assistant/assistant.contract.ts` (the turn body; `documents` from epic 01 ticket 03)

## Requirement

New analysis offers Describe it to the Assistant, and pressing Draft the analysis opens the Conversation on the page with the question and the documents.

- The left list, under "Without a template", gets "Describe it to the Assistant" with the line "It picks the data and drafts the blocks from your question", before "Start from the data". It is absent when the person lacks `analyses.create`, when the Assistant is disabled (`VITE_ASSISTANT_ENABLED` not true) or when the Assistant store reports it unavailable. `?start=describe` on the route selects it (Home's link); when the option is absent the query is ignored.
- The detail, in this order: heading "Describe it to the Assistant"; the sentence "Write the question the way you would ask a colleague. The Assistant checks the data, proposes a plan, and waits for you before it builds anything."; the label "Your question" with a textarea (placeholder "Which send-out tests come back after the patient is discharged, and from which reference labs?"); the `Attach` row from `@helios/ui` bound to the documents store, with its items and errors; "Examples" with three buttons that put their text in the question: "Which tests are repeated within 24 hours without a change in the patient?", "How long do ED troponin results take, by hour of the day?", "Which providers order vitamin D most often, against their peers?"; the primary button "Draft the analysis" with the hint "Creates a draft and opens it with the plan in the Assistant". The button is disabled while the question is blank or a document is still uploading.
- Pressing Draft the analysis starts a new Conversation on this page (as `askHere` does) whose first turn carries the question as `text`, the ready document ids as `documents`, and in `context` the page plus `analysisDefaults: { periodStart, periodEnd, serviceLine }` from the first entry of PERIODS and "All". The dock opens on it. The detail switches to the sent state: the question read-only, the document names under it, the line "The Assistant is drafting the plan in the Conversation.", and a "Start over" button that returns to the empty form (the Conversation stays as it is). A failed send shows "Could not reach the Assistant" in place of the line with the form kept.
- The person's message in the Conversation shows the attached document names under the text (one line, comma-separated), from the turn's `documents` and the documents store.
- Tests: the option present and absent for the three reasons, `?start=describe`, examples fill the question, the button's disabled rules, the turn body sent (text, documents, analysisDefaults), the sent state, Start over.

## Acceptance

1. Given New analysis with the Assistant enabled, then the list shows "Describe it to the Assistant" under "Without a template" and `?start=describe` opens its detail.
2. Given the detail, then it shows the heading, the sentence, "Your question", the attach row, the three examples and "Draft the analysis" with its hint, in that order; the button is disabled with a blank question.
3. Given a question typed and `policy.md` attached, when Draft the analysis is pressed, then the dock opens with a new Conversation whose first message shows the question and "policy.md" under it, and the detail shows "The Assistant is drafting the plan in the Conversation."
4. Given that Conversation, then within three minutes a box with Reject and an approve button appears (the plan from the service), and `GET /analyses` has no new analysis.
5. Given a viewer (no `analyses.create`) or `VITE_ASSISTANT_ENABLED` unset, then the option is absent.
6. Given the sent state, when Start over is pressed, then the form is empty again.

## Constraints

- No modal; everything in the detail. `@helios/ui` components only.
- Vocabulary: "Assistant", "Conversation", "Plan", "document"; never "chat", "upload".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Creating the analysis (ticket 02); the Plan card's look (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
