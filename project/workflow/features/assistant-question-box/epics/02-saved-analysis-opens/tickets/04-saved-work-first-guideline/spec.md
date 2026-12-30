# Ticket 04 · The Assistant's guideline: saved work comes first

Feature: `assistant-question-box` · Epic: `02-saved-analysis-opens` · Size: S · Depends on: `02-saved-analysis-opens/02-open-saved-in-this-conversation`

## Read first

- `docs/modules/02-analysis/assistant-opens-saved/brief.md`, sections "Which one fits", "Contracts and data" (last point), "Planning notes"
- `docs/decisions/0043-a-report-belongs-to-one-analysis-and-saved-work-comes-first.md`, point 7
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md`, decisions 1, 2 and 4, points L5, L6, L7
- `AGENTS.md` (rules 1, 2, 9, 13, 20, 21)
- `services/assistant/.agent/README.md` (how instruction files are written)
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md` (the point "A question an installed playbook covers is answered with that playbook's analysis"), `.agent/agents/assistant.md` line 48, `.agent/skills/product/tool-choice/SKILL.md`, `.agent/skills/product/analysis-versions/SKILL.md`
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`, `strands-assistant-harness.spec.ts` (how structure is tested)

## Requirement

The Assistant's instructions say that saved work comes before the playbook: in a conversation with no analysis open, when a saved analysis of the Organization fits the question, it is opened with `open_saved_analysis` and the answer is given from it; a new analysis from the playbook is not made. When it cannot tell which saved analysis is meant, it asks. When none fits, it answers as today. The instructions give the facts it has to decide with (`titration_list_library`: name, playbook it started from, latest version, what that version changed, who saved it and when) and the outcomes; they give no rule for matching a question to an analysis and no wording.

## Acceptance

1. The guideline is in the Assistant's `.agent` files, in English, in the skill that already covers answering with an analysis; the point that sends every playbook question to a new analysis is replaced, not kept beside it.
2. The guideline names the two outcomes (open one and answer from it; ask which) and the case with no saved analysis (as today), and says the opened analysis is always the latest version and that nothing asks about versions.
3. It says what the tool's answer means when the data could not be brought up to date (`dataIsCurrent: false`): the person is told.
4. A structural test covers the rule: with a saved analysis that fits and a question about it, the turn calls `open_saved_analysis` and does not call `titration_create_page_analysis`. The test asserts tool calls only, never the words of an answer.
5. In the running product: asking again a question whose analysis is saved opens that analysis and leaves the count of analyses in the Library unchanged.

## Constraints

- No script: no sample answer, no list of triggers, no matching rule, nothing about what the Assistant cannot do or what used to exist.
- Instruction files stay under their length limit and in the skills index; no prompt text in TypeScript.
- A conversation that already has an analysis open keeps today's behaviour (L6).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The question box for "which one": epic 03 adds how the question is asked.
- Start, where a question is picked (`start-saved-per-question`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
