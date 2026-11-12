# Ticket 02 · Orchestrator runs what it writes

Feature: `analysis-one-shot` · Epic: `03-blocks-that-run` · Size: M · Depends on: `01-knowledge-library/03-skills-rewritten-to-the-template`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/.agent/README.md`, `skills/TEMPLATE.md`
- `services/assistant/.agent/agents/assistant.md` (the block flow at the "New block", "Existing block", "Fix it" and "Create an analysis" paragraphs)
- `services/assistant/README.md`: Send a turn (Confirmations: `plan_step` with `line`; Stopped Plan), Agents
- `services/assistant/src/conversation/plan.ts`, `tools/plan-step.ts`, `tools/README.md`
- `apps/web/src/pages/analyses/analysis-tools.ts` (`read_analysis`, `set_block_code`, `save_version`) and `analysis-run-tools.ts` (`run_block`, `run_analysis`: what they return, including rows and status)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/brief.md` (decisions 5, 7, 8, 13)

## Requirement

The orchestrator's knowledge changes so that a block it writes or changes is delivered only with a result:

- After `set_block_code` on a block, it calls `run_block` for that block and reads the outcome (status, rows, error). A step of a Plan is reported `done` only when the run is ok; its `line` states what landed and the size: "Wrote and ran block 3 · 13 rows", "Wrote and ran block 5 · chart drawn", "Wrote block 6 · commentary". A failed run goes to the fix flow (this ticket: one fix through the block author and one more run, then report `failed` with the error in plain words; ticket 03 extends the chain and the question).
- The same rule applies to a new block, a changed block and a fix in an existing analysis: run after writing, report with the result. Code stays unsaved; Save version is offered, not done (Describe it is the exception, ticket `04/02`).
- The Plan's closing line, when the Plan had steps, is read from the data, not composed from memory: after the last step, `read_analysis` (and the runs it reports) gives the counts: "N blocks, M ran ok · K in the Document" plus "version X saved · R runs" when the Plan saved and ran (ticket `04/02`). A number the Assistant cannot read is left out, never guessed.
- The orchestrator stops mentioning templates: the "Create an analysis" paragraph offers `titration_create_analysis` or `titration_create_analysis_from_data` and no template; the TPAD block-2 suggestions stay only as examples of the kind of block that follows a data block, not tied to a template. `search_tools` still finds `titration_create_analysis_from_template`; the orchestrator uses it only if the person names a template that exists.
- `assistant.md` stays under 150 lines; the knowledge-files test asserts the run-after-write rule, the line format with rows, the closing line read from the data, and the absence of the template mention.

## Acceptance

1. Given the Editor of the sample analysis, when the person asks "Add a chart of pending tests per week" and approves, then the stream shows `set_block_code` followed by `run_block` for the same block before `plan_step` `done`, and the `done` line contains "ran" and a row count or "chart".
2. Given a block whose first run fails, when the Plan continues, then the stream shows one `delegate_block-author` fix task and a second `run_block` before the step is reported `done` or `failed`.
3. Given a Plan with steps that finished, when the turn ends, then the answer's last line has the form "N blocks, M ran ok · K in the Document" with numbers equal to what `GET /analyses/<id>` reports.
4. Given `assistant.md`, then it contains no "template" except the sentence about a template the person names, and the unit tests assert it.

## Constraints

- Knowledge, not a script; the orchestrator still decides what the request needs.
- No new tool unless the result of `run_block` does not carry rows and status; if a tool contract must change, state it in the report and keep the web's client tool compatible.
- Product vocabulary; no "chat"; "unsaved" stays the word for code not saved.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The three-run limit, the stronger-model fix and the plain question (ticket 03).
- Saving a version in Describe it (ticket `04/02`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
