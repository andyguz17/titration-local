# Ticket 03 · Bounded fix chain

Feature: `analysis-one-shot` · Epic: `03-blocks-that-run` · Size: L · Depends on: `03-blocks-that-run/02-orchestrator-runs-what-it-writes`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (subagents as `delegate_<id>`, model per agent file)
- `docs/decisions/0018-assistant-contract.md` (amendments on Plan, questions, stop and continue)
- `services/assistant/README.md`: Send a turn (Confirmations, Questions, Stopped Plan, Continue), Agents, Configuration
- `services/assistant/src/conversation/plan.ts`, `tools/plan-step.ts`, `tools/ask-person.ts`, `infrastructure/delegate-tool.ts`, `agent-definition.ts`, `infrastructure/agent-library.ts`, `infrastructure/harness-agent-factory.ts`, `src/config/app-config.ts`
- `services/assistant/.agent/agents/assistant.md`, `block-author.md`
- `services/titration/README.md`, the HFS data source paragraph (failure reasons: `Data is not available`, `Timed out after N s`, `View <name> is not available`, HFS's own statement message)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/brief.md` (decision 6) and `.claude/workflow/features/analysis-plans/brief.md` decisions 6 to 8 (what this ticket amends)

## Requirement

A block gets a bounded number of chances inside one Plan step, enforced by the service and described in the knowledge:

1. **Three runs per block and step.** Run 1 after the first code; if it fails, fix 1 by the block author and run 2; if it fails, fix 2 by the block author **on the stronger model** and run 3. The service counts the runs of a block within a step: a fourth `run_block` call for the same block in the same step fails with a sentence the model reads ("Block N has been run three times in this step; ask the person"). The count is stored with the Plan step (`attempts`) and visible in `GET /conversations/{id}` on the step; it is logged in the `assistant.plan_step` line as a number, never with code or error text.
2. **The stronger model.** The block author's agent file names its usual model; a fix task may be delegated with `{ task, context, escalate: true }` (or an equivalent single option on `delegate_block-author`), which runs the same agent file with the model named by `ASSISTANT_ESCALATION_MODEL_ID` (default `claude-opus-5-5`, documented in Configuration). No second agent file; the knowledge stays in one place. The `assistant.model_call` line shows the model used.
3. **Then a plain question.** After the third failed run, the orchestrator calls `ask_person` with a question in plain words: what could not be done, why in one clause without jargon (no SQL, no stack, no column names unless the person used them), a recommendation, and 2 to 4 options that include continuing without this block and stopping here, plus an alternative when the author offered one ("Rank by volume instead"). The step shows `asking`, as the contract already does. The answer continues the Plan: "continue without it" marks the step `failed` with a plain line and leaves the block out of the Document; "stop" ends the Plan as stopped; an alternative becomes a new fix task with its own run (one more, then the question again, never a loop beyond that).
4. **Infrastructure failures are not retried.** When a run fails with a data-source reason (`Data is not available`, `Timed out`, HFS unreachable, or the MCP tool itself failing to reach Titration), no fix is delegated; the step is reported `failed` with the line "The data source is not answering right now" and the Plan stops (`reason` `failed`), so Continue retries the step later. The knowledge says this; the service makes the distinction available to the model through the `run_block` result or the error text it already carries.
5. **Empty or oversized results are fixes, not failures.** A run that returns 0 rows, or more rows than the result cap, counts as a failed run for the attempt count and the author adjusts the query; the knowledge says so and the orchestrator's line says what changed ("Widened to all service lines").
6. The web shows nothing new: the question card and the Stopped Plan with Continue already exist. `apps/web` is untouched unless the `plan.step` payload gains `attempts` and a test needs it.

`assistant.md` and `block-author.md` carry the rules in their sections, under 150 lines each; the knowledge-files test asserts them; unit tests cover the attempt counter, the fourth-run refusal, the escalation model selection and the infrastructure classification.

## Acceptance

1. Given a request whose block fails three runs, when the Plan runs, then the stream shows exactly three `run_block` calls for that block (two `delegate_block-author` fix tasks between them, the second with the escalation model in the `assistant.model_call` log) and then a `question` event with 2 to 4 options including one that continues without the block and one that stops.
2. Given that question, when the person answers "Stop here", then the turn ends `stopped`; when the person answers "continue without it", then the step is `failed` with a plain line, the block is out of the Document, and the Plan goes on with the next step.
3. Given HFS stopped, when any new query block runs, then only one `run_block` is made, the step is `failed` with "The data source is not answering right now", the Plan stops and Continue is offered; with HFS back, Continue finishes the step.
4. Given a fourth `run_block` attempt on the same block in a step (unit test), then the tool answers the refusal sentence and the step keeps `attempts` 3.
5. `GET /conversations/{id}` shows `attempts` on the step; no log line carries code, SQL or error text beyond the classification.

## Constraints

- One agent file for the block author; the model override is a delegation option, not a copy of the knowledge.
- Questions in plain words: the test asserts the knowledge forbids SQL and column names in the question unless the person used them.
- Product vocabulary; Plan, step, block, Document, Continue.
- Nothing is undone on failure (analysis-plans decisions 6–8 stay).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any retry of model errors (rate limit, network); the existing harness handling stays.
- Changes to the Plan card or the question card in the web.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
