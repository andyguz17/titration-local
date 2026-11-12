# Ticket 02 · Describe it ends saved and run

Feature: `analysis-one-shot` · Epic: `04-one-shot-describe` · Size: M · Depends on: `03-blocks-that-run/03-bounded-fix-chain`, `04-one-shot-describe/01-tpad-analysis-type-skill`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, point 2 (Describe it) and the Decision log
- `docs/decisions/0018-assistant-contract.md` (Plan amendment)
- `services/assistant/README.md`: Send a turn (Confirmations, Stopped Plan with `moved`, Continue)
- `services/assistant/.agent/skills/pages/page-analyses/SKILL.md` (section "New analysis: describe it"), `agents/assistant.md`
- `services/assistant/src/conversation/plan.ts` (step kinds, 8-step cap), `infrastructure/hand-over.ts`, `infrastructure/system-prompt.ts` (the `/analyses/new` context line)
- `apps/web/src/stores/assistant.handover.ts`, `assistant.plan.ts`, `apps/web/src/shell/AssistantConfirmation.tsx`, `AssistantPlanSteps.tsx`, `apps/web/src/pages/analyses/analysis-tools.ts` (`save_version`), `analysis-run-tools.ts` (`run_analysis`)
- `apps/web/src/pages/analyses/DescribeDetail.tsx` (copy: "waits for you before it builds anything", "Creates a draft and opens it with the plan in the Assistant")
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/brief.md` (decisions 5, 7, 11) and `.claude/workflow/features/analysis-plans/brief.md` decision 10

## Requirement

Describe it ends with a saved, run analysis:

- **The Plan.** On New analysis the Plan the orchestrator proposes has at most 7 block steps and one last step titled exactly "Save version 0.1 and run the analysis" (kind `other`). The service rejects a New-analysis Plan whose last step is not that one with a sentence the model reads, the same way it rejects 9 steps, so the person always sees it on the card. The Plan card needs no change: it lists the steps as today.
- **The steps.** After Approve plan and the hand-over to the Editor (unchanged), each block step writes the code, runs the block and reports with its result (epic 03), placing the block in the Document or out of it as the Plan says; a data block (block 1, the data) stays out as the design says; aggregate and chart blocks meant for readers go in. The last step calls `save_version` (the first version, 0.1) and then `run_analysis`, waits for the run with `titration_get_run`, and reports "Saved version 0.1 · run finished · N blocks ok".
- **Documents.** What the orchestrator learned from the attached documents while drafting (through the document reader) travels into every block-author task's `context` in the Editor, so the steps follow the person's own definitions. The knowledge states this.
- **Closing line.** Read from `read_analysis` and the run: "N blocks, M ran ok · version 0.1 saved · 1 run · K in the Document", as epic 03 defines; numbers never guessed.
- **Copy.** `DescribeDetail.tsx` keeps "waits for you before it builds anything" (true: nothing exists before Approve plan) and changes the hint under the button to "Creates the analysis, builds and runs the blocks, and saves version 0.1 after you approve the plan". No other web copy changes. The Analysis brief's Decision log and pending row 135 are referenced in the report, not edited here.
- `page-analyses` and `assistant.md` stay under 150 lines; the knowledge-files test asserts the last-step rule, the save-then-run order and the documents-into-context rule; a unit test in `plan.ts` covers the last-step validation on New analysis.

## Acceptance

1. Given New analysis with the TPAD description of the epic's S1, when the Plan appears, then its last step reads "Save version 0.1 and run the analysis" and there are at most 7 steps before it.
2. Given Approve plan, when the Plan finishes in the Editor, then every block shows a data line (none "Not run yet"), History lists v0.1, Runs lists one run, the Document segment shows blocks with results, and the closing line matches `GET /analyses/<id>` (blocks, blocks with a result, blocks in the Document), `GET /analyses/<id>/versions` (one) and `GET /analyses/<id>/runs` (one).
3. Given a description with an attached document that defines "pending" in its own way, when the steps run, then at least one block-author task's stored `context` contains text from the document's reading.
4. Given a Plan the model proposes on New analysis without the last step (unit test), then `confirm_plan` fails with the sentence and the person sees nothing until the corrected Plan.
5. The web tests for Describe it pass with the new hint; `pnpm --filter @titration/web check` green.

## Constraints

- Nothing exists before Approve plan (analysis-plans decision 10 stays).
- Saving happens only as the Plan's named last step; in an existing analysis nothing changes (epic 03).
- Product vocabulary: Plan, Approve plan, Save version, Document, run; version numbers as the service gives them.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Templates, Start from the data, context documents kept per analysis (part-2).
- Artboard updates (pending row 135).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test`, `test:e2e` and `pnpm --filter @titration/web check`, `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
