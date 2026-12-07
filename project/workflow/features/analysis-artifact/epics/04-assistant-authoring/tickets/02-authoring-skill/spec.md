# Ticket 02 · How the Assistant writes an analysis

Feature: `analysis-artifact` · Epic: `04-assistant-authoring` · Size: M · Depends on: `04-assistant-authoring/01-mcp-tools`, `01-page-frame/03-page-scope`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`, `0018-assistant-contract.md`, `0010`
- `docs/design/modules/01-conversation/brief.md` ("Patterns fixed here": the shape of an answer; walkthrough 3: when a question deserves an artifact)
- `services/assistant/README.md` ("Agents", "Flags"), `services/assistant/.agent/agents/assistant.md`, `.agent/skills/` (`blocks/`, `pages/`, `product/tool-choice`), `src/conversation/tools/README.md`
- Everything that exists only for blocks: `.agent/agents/block-author.md`, `.agent/skills/blocks/analysis-{sql,compute,chart,commentary}`, `src/conversation/block-run-limit.ts`, `tools/block-run-count.ts`, `tools/step-runs.ts`, `step-done.ts`, `infrastructure/try-block-limit.ts`, `infrastructure/new-analysis-plan.ts`, the block part of `infrastructure/data-profile-first.ts`, the step kinds and `blockId` in `plan.ts`, `tools/plan-step.ts` and `tools/ask-person.ts`, and their wiring in `strands-assistant-harness.ts`, `harness-agent-factory.ts` and `client-tools.ts`
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (how the table of a skill is kept equal to a generated schema)
- `apps/web/src/stores/assistant.plan.ts` (`isHeldPlan`, `waitsOnHeldPlan`), `stores/assistant.ts` (`followPlanStep`, `showBlock`, `leaveDeleted`), `shell/AssistantConfirmation.tsx`
- `packages/ui/schemas/page-scope.v1.json`

## Requirement

The Assistant learns to make and change an analysis, and forgets blocks.

**A new skill, `analysis-page`**, loaded by the orchestrator, which authors directly (no sub-agent). It says, as principles and not as scripts:

- When: a question whose answer is several numbers, a chart or a table becomes an analysis; one fact is answered in text (Conversation brief, walkthrough 3). The Assistant judges.
- How: look at the data first (the data profile and the views), write the calculations, ask for each to see that it answers and what it returns, then write the page. One analysis per question unless the person is changing the one that is open.
- A calculation: a name that says what it is, SQL as one read query over views or Python with the binding that exists, the parameters it accepts. Anything heavy is computed in a calculation, never in the page.
- The page: clean declarative JSX with React and the kit only. The skill carries the kit as a table (export, what it is for, its props) that a test keeps equal to `page-scope.v1.json`, and the list of what a page may not contain with the reason: iteration is `map`, `filter` and `reduce` over the rows; a page never waits by itself, its data comes from `useCalculation`. Layout and controls are the Assistant's to choose for the question; kit components are preferred so the page looks like the product, and markup or a component of its own is fine when the kit has none.
- A refusal of the write door is read and fixed, not reported to the person.
- Numbers: it quotes only what `titration_run_calculation` returned, in the same turn.
- The answer: two sentences at most on what was found, then nothing that repeats the page's figures. It names the analysis by its title and says plainly what could not be calculated and why.
- Origin: `{ "kind": "assistant" }` always, until playbooks exist.

**No Plan by default.** The rule "never change anything without a confirmed Plan" leaves the orchestrator's prompt and the `tool-choice` skill. In its place: making or changing an analysis needs no Plan; a Plan is for a request with several parts or when the person asks for one; a question to the person is for a real doubt that the data cannot settle. The Plan tools stay as they are.

**Blocks leave.** The files and code listed in "Read first" that exist only for blocks are removed with their tests, including the step kinds `query`, `compute`, `chart` and `measure`, `blockId` on a Plan step and on a question, and the rule that a New analysis Plan ends with save and run. The orchestrator's fixed tools gain the six tools of `01-mcp-tools`.

**The web stops holding Plans.** `isHeldPlan` and `waitsOnHeldPlan` are removed with their uses and tests, with the sentence "Analyses and reports cannot be made from a conversation yet." The code that follows a Plan step into the workbook's editor (`followPlanStep`, `showBlock`, `leaveDeleted`) is removed.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a new conversation, when the person asks "How many patients do we have, by gender? Show it as an analysis.", then the turn's stream has no `confirm` event, has `tool.finished` events for `titration_write_calculation`, `titration_run_calculation` and `titration_write_page`, and ends with `done`.
2. After that turn, `GET /analyses?conversationId=<the conversation>` lists exactly one analysis; it has a page, at least one calculation, `origin.kind` `assistant`, and its page imports only `react` and `@helios/ui/page`.
3. The answer text has at most two sentences before the turn ends, and every number in it appears in the rows the turn's `titration_run_calculation` results returned.
4. Given the question "How many patients do we have?", then the turn answers in text and creates no analysis.
5. Given a question the data cannot answer ("What will our readmission rate be next year?"), then the Assistant says so in text and creates no analysis.
6. The skill's table of the kit equals the exports of `page-scope.v1.json`; a test fails when they differ.
7. No file under `services/assistant` names a block tool, a block skill or `block-author`; the web shows no "cannot be made from a conversation yet".

## Constraints

- Decide tools, context and principles; never script what the Assistant says or does per scenario (owner, 2026-11-12 and 2026-11-24).
- Vocabulary of AGENTS.md rule 9 in every prompt and skill: Assistant, Conversation, Plan; never "chat", "block", "commit".
- The model of each agent is not changed.
- A removed thing leaves no compatibility path and no dead test (AGENTS.md rule 20).
- TypeScript 6 for the Assistant service (`backend` skill).
- The Plan card, a question and a confirmation keep working as they do today for tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Checking that the page renders before answering: the client tool arrives with `05-panel/03-render-check`, which also adds its rule to this skill.
- Answering from an installed playbook (`playbook-install-and-use`).
- A switch for the person to turn planning on by hand (pending row 261).
- Speed (pending row 225).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
