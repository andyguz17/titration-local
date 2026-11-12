# Ticket 02 · The trace for every turn

Feature: `plan-feedback` · Epic: `02-trace-line` · Size: M · Depends on: `02-trace-line/01-ui-trace-component`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/plan-feedback/brief.md` (decisions 1, 4)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`; `apps/web/README.md` ("Assistant dock", "Describe it and the Plan", "Rules")
- `docs/design/modules/00-shell/brief.md` "States" Loading; artboards `docs/design/mockups/shell/Assistant-Trace.dc.html`, `docs/design/mockups/analysis/Create-Blank.dc.html` (the folded "Thought for 6 s" above the intro while the Plan waits) and `Workbook-Task.dc.html` (the trace under the approved card)
- `apps/web/src/shell/AssistantConversation.tsx`, `AssistantWorking.tsx` (+ test), `workingLine.ts`, `AssistantActionLines.tsx` (+ test), `AssistantThought.tsx` (+ test), `AssistantConfirmation.tsx`
- `apps/web/src/stores/assistant.ts` (`openThoughts`, `toggleThought`), `assistant.turns.ts` (`applyTurnEvent`, `turnOfRecord`, `thinkingMs`), `assistant.types.ts` (`StoredStep`), `apps/web/src/stores/assistant.pause.test.ts` (`workingLineOf` cases)
- `packages/ui/src/components/assistant-panel/trace.tsx` (ticket 01)

## Requirement

Every turn in the Conversation shows one `Trace` in place of the working line, the action lines and the thought toggle.

- Position: under the question (after the documents) for a turn without a Plan card; for a turn with a Plan card, the lines produced before the `confirm_plan` call sit above the card (the planning trace, folded "Thought for N s" or "Worked for N · k steps" once the card is on screen) and the lines produced after the person approved sit under the card (the execution trace). The answer text and the turn status follow as today.
- Working (turn pending, no answer text yet, or a Plan running): `working` true; the live text is the newest of the last thinking sentence and the last tool line (`label` while the tool runs, as `workingLineOf` phrases it today: "Connecting…", "Thinking…", "Consulting <tool>…", "Working: <delegate> · consulting <tool>…", "Working in the page…"; the step's `line` once it finished). The planning trace of a waiting Plan is not working.
- Done (turn answered, stopped or failed, or the Plan finished): `label` is "Thought for N s" when the trace has no tool line, "Worked for N · k steps" when it has k ≥ 1 tool lines; N from `thinkingMs` plus the tool durations of that part of the trace.
- Body: thinking paragraphs, then one group without title holding every tool line in order (text = the step's `line` or its label; "<Agent> · " prefix for a subagent step as `AssistantActionLines` does; `durationMs`; `failed` with the error text; `link` as the router `Link` labelled "Open" when the step has one). `plan_step` and `confirm_plan` calls draw no line.
- Open state per trace in the store (rename `openThoughts` to the new name); not persisted, so a reload shows every trace closed. Opening a working trace keeps it open while lines arrive.
- `AssistantWorking`, `AssistantActionLines`, `AssistantThought`, `workingLine.ts` and their tests are removed or folded into the new `AssistantTrace` (+ test) and a `trace.ts` helper (+ test) that computes the two parts, the live text and the labels; `apps/web/README.md` "Assistant dock" describes the trace in two sentences.
- Tests: live text precedence (thought vs tool line), labels, split around the Plan card, closed after `turnOfRecord`, Open link rendered, no line for `plan_step`.

## Acceptance

1. Given a plain question, when it runs, then one line with a spinner reads "Connecting…" then "Thinking…" with the last thought in italics, and once answered reads "Thought for N s"; no other line appears between the question and the answer.
2. Given a turn that called one tool, when answered, then the line reads "Worked for N s · 1 step" and opens to the thinking and the tool line with its duration.
3. Given the line opened while the turn runs, then new lines append and the last one carries the spinner; given a page reload, then the line is closed.
4. Given a waiting Plan card, then the folded planning trace sits above the card and nothing works; given the Plan approved, then a working trace appears under the card.

## Constraints

- The dock reads the store only (README "Stores"); pages never call HTTP; only `shell/` imports `react-router` (`boundary.test.ts`).
- Vocabulary: Assistant, Conversation, Plan; never "chat".
- No custom CSS in the app beyond layout utilities; the library draws.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Grouping by Plan step (ticket 03). One Plan card per Plan and the spinner in the step (epic 03).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
