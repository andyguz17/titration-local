# Ticket 02 · Sample instructions and roadmap

Feature: `assistant-context-and-tools` · Epic: `03-run-result-sample` · Size: S · Depends on: `03-run-result-sample/01-run-tools-return-sample`

## Read first

- `AGENTS.md` (rules 1, 3, 8, 9, 13)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-context-and-tools/brief.md` (decision 5 and its reason)
- `services/assistant/.agent/README.md` (knowledge file rules)
- `services/assistant/.agent/agents/assistant.md` (the sentences about verifying with `run_block`, "read the outcome: status, rows and error", empty or oversized results)
- `services/assistant/.agent/agents/block-author.md` (the "Sized" rule, expected shape)
- `services/assistant/.agent/skills/product/tool-choice/SKILL.md` (the line on what `run_block` and `run_analysis` return)
- `services/assistant/.agent/skills/pages/page-analysis-editor/SKILL.md` and `skills/blocks/analysis-commentary/SKILL.md` ("Cite the run you read")
- `services/assistant/README.md` ("Block runs") and `src/conversation/tools/README.md`
- `ROADMAP.md` (its own rules at the top; the line "give the Assistant block values, not only counts ([#43])" under "Decided fixes to what is shipped")

## Requirement

The Assistant's instructions and skills describe the table outcome of "Run block" and "Run analysis" and what it is for:

- The outcome carries columns, the total and a sample of the first rows. The sample exists to check that a query ran and is shaped as expected, and to describe a result that came whole.
- When the result came whole (`truncated` false) the Assistant can quote its values and say how they move.
- When it is truncated, the Assistant says how many rows it read of how many, describes columns and shape only, never concludes about the whole table, and proposes a block that aggregates when the person wants a conclusion.
- The Assistant never asks for bigger results to analyse data itself; blocks do the analysis.
- A commentary cites only values the Assistant actually read.

`ROADMAP.md` moves the #43 item the way the file's own rules say a delivered item moves, leaving the paired #42 item as it is (another feature owns it). `services/assistant/README.md` and `src/conversation/tools/README.md` describe the new outcome where they describe block runs.

## Acceptance

1. `assistant.md`, `tool-choice/SKILL.md` and `page-analysis-editor/SKILL.md` state the rules above; no knowledge file still says the outcome of a table is only a row count.
2. Given the stack is up, when a person asks "Run block N and tell me what it shows" for a block with a small table, the answer quotes values and how they move, and does not send the person to the Editor to read them.
3. The knowledge file guards pass and every touched skill stays under 150 lines.
4. `ROADMAP.md` no longer lists #43 as pending work and still lists #42 where it was.

## Constraints

- Prompt text lives in `.agent` files only. The numbers of the limits (30 rows, 6,000 characters) are not written in instructions: the outcome says what was read.
- Vocabulary: Assistant, Conversation, Plan, block, Document, Organization (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any code change in `src/` or in `apps/web`.
- Rewriting skills beyond the sentences about run outcomes.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
