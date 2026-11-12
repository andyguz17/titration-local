# Ticket 02 · Approval creates the analysis

Feature: `analysis-plans` · Epic: `03-describe-it` · Size: M · Depends on: `02-plan-in-the-service/02-plan-with-steps-and-progress`, `01-documents/01-titration-documents-store`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decisions 5, 8, 10; the fixed points)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`
- `services/titration/Titration.Application/Analyses/CreateAnalysisFromTemplate/`, `CreateAnalysisFromData/`, `DraftAnalysis.cs`, `NewAnalysisDetails.cs`, `services/titration/README.md` (Idempotency-Key rule)
- `services/mcp/Titration/LibraryTools.cs` (`titration_create_analysis_from_template`, `EditorLink`), `services/mcp/README.md`
- `services/assistant/.agent/agents/assistant.md`, `.agent/skills/page-analyses/SKILL.md`, `tool-choice/SKILL.md`; `services/assistant/src/conversation/send-turn/turn-runner.ts` (how a turn ends), `turn.ts` (the plan of epic 02 ticket 04: `reason`)
- `apps/web/src/stores/assistant.writes.ts` (re-read after MCP write tools), `apps/web/src/stores/assistant.ts`, `apps/web/src/shell/useShellClientTools.ts` (`navigate`), `apps/web/src/pages/analyses/useAnalysisClientTools.ts`

## Requirement

Approve plan on a Describe it Conversation creates the analysis with the Plan's name, links the documents, hands the Plan over to the Editor and goes on there.

- `services/titration`: `POST /analyses` with `{ name, periodStart, periodEnd, serviceLine }` and the `Idempotency-Key` header creates a Draft analysis in Unsorted with no blocks: 201 the whole analysis (200 with the same analysis when the key repeats); 400 `validation-failed` ("Name is required") on a blank name; the same period rules as the other creates. README updated.
- `services/mcp`: `titration_create_analysis` (`ReadOnly = false`), input `{ name, parameters, documentIds? }`: creates through `POST /analyses` (a fresh idempotency key per call), then links each document with `POST /documents/{id}/link`; `line` "Created <name>", `link` to its Editor, `data` with the analysis id. A link failure makes the tool fail with "Created <name>, but a document could not be attached" after the analysis exists.
- `services/assistant`: the orchestrator's rules for the New analysis page (page kind of `/analyses/new`; the skill `page-analyses` or a new `page-analysis-new` if the kind is distinct): on a turn with a question, read each attached document with `delegate_document_reader` (one question: what the document is about and what rules it sets), list the views with `titration_list_views`, and propose `confirm_plan` with `name`, the one-sentence `plan` and 2 to 8 `steps` (one block per step, kinds from the block types); nothing else before approval. On accept: call `titration_create_analysis` with the name, `context.analysisDefaults` as parameters and the turn's `documents`; then end the turn. The service ends a turn whose plan is accepted on the New analysis page right after `titration_create_analysis` finishes: the turn is `stopped` with `plan.reason: "moved"`, every step `pending`, and the closing line "Opening <name>" (the orchestrator does not run steps on that page). On reject: answer that nothing was created.
- `apps/web`: when the Conversation receives the `tool.finished` of `titration_create_analysis` with its link, the page navigates to that Editor; once the Editor has registered its client tools, the store calls `continue` on the stopped turn (epic 02 ticket 04) with the Editor's context, so the Plan goes on with the analysis tools available and the chip reads "On <name> · Editor". The hand-over happens once; a turn stopped for any other reason waits for the person's Continue (epic 04).
- Logging: creation and hand-over with ids.

## Acceptance

1. Given `POST /analyses` with a name and the default parameters and an `Idempotency-Key`, then 201 with `"blocks":[]`, `"lifecycle"` Draft and the name; the same key again answers 200 with the same id; a blank name answers 400 "Name is required"; no key answers 400 `idempotency-key-required`.
2. Given the Assistant on the New analysis page asked "Use titration_create_analysis to create an analysis named 'Created by tool' with period 2026-07-01 to 2026-09-30 and service line All, and attach document <id>" (accepting the confirmation), then `GET /analyses` lists it with no blocks and `GET /analyses/<id>/documents` lists the document.
3. Given a Describe it Conversation (ticket 01) whose Plan waits, when the approve button is pressed, then the Conversation shows "Created <name> · Open", the browser goes to `/analyses/<id>/editor` with that name in the head, the chip reads "On <name> · Editor", and within four minutes the Editor shows at least one block and the Conversation's composer shows Send again.
4. Given that, then `GET /conversations/<id>` shows the first plan turn `stopped` with `plan.reason` `moved` and a later turn with `plan.continuedFrom` set and steps `done`.
5. Given a Describe it Plan waiting, when Reject is pressed, then `GET /analyses` count is unchanged and the Conversation says nothing was created.

## Constraints

- Nothing exists before approval (decision 10): no analysis is created by reading or planning.
- The hand-over is the only automatic continue in the product; it happens on the page the person is already looking at.
- Vocabulary: "Created <name>", "Opening <name>"; never "draft created" with "chat".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Plan card's look and the Continue button (epic 04 ticket 01); renaming later (epic 04 ticket 03).

## Definition of done

- Tests for the new behaviour pass (titration handler and endpoint tests, MCP tool test, assistant unit test for the `moved` ending, web store test for the hand-over) and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/mcp check` and `test`, `pnpm --filter @titration/assistant check` and `test`, `pnpm --filter @titration/web check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
