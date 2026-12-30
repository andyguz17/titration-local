# Ticket 04 · Save as playbook starts a turn of the Assistant

Feature: `assistant-question-box` · Epic: `04-playbook-name-and-details` · Size: S · Depends on: `04-playbook-name-and-details/02-assistant-writes-and-keeps-details`

## Read first

- `docs/modules/12-playbooks/playbook-auto-name-and-details/brief.md`, read with `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md` decision 7 and pending row 364 of `docs/design/05-pending.md`
- `AGENTS.md` (rules 1, 2, 3, 9, 20, 21)
- `.agents/skills/ui/SKILL.md`, `services/assistant/.agent/README.md`
- How a control starts a turn today: `apps/web/src/services/assistant/assistant.contract.ts` (53-54 `TurnControl`), `apps/web/src/pages/conversation/useCreateReport.ts` (`useControlRequest`, module-private), `createReport.ts`, `apps/web/src/shell/turnControl.ts` (`PROGRESS`, `WORDS`), `controlWords.ts`, `AssistantConversation.tsx` (114-117)
- Save as playbook today: `apps/web/src/pages/conversation/AnalysisPanel.tsx` (75-78, 131), `useStartPlaybook.ts` (creates the draft, records the action "chose", opens the studio; no turn)
- `services/assistant/README.md` (102, controls), `services/assistant/src/conversation/infrastructure/system-prompt.ts` (168-172), `.agent/skills/product/playbook-studio/SKILL.md`, `.agent/skills/product/report-from-analysis/SKILL.md` (how a control kind is explained to the Assistant)

## Requirement

Choosing "Save as playbook" on an analysis creates the playbook as today and then starts a turn of the Assistant in that conversation, with no message typed, so the Assistant writes the playbook's name, purpose, questions and Guide from the analysis at once (decision 7).

- The turn is a control turn, as Create report is: the conversation shows "You chose Save as playbook" in the place of a person's bubble, exactly once. The action recorded today for the button must not draw a second tag or a second list.
- The Assistant's knowledge says what a turn of this kind means, as a guideline: the playbook was just made from the open analysis; describe it from what the analysis does; ask the person nothing.
- The name follows ticket 01: a title the person gave to the analysis stays the playbook's name and is the person's; otherwise the Assistant names it.
- While another turn runs in the conversation the button behaves as the other controls do today.
- If the turn cannot start, the playbook still exists and opens, and the failure is told.

## Acceptance

1. Given an analysis open in a conversation, when the person chooses "Save as playbook", then the studio opens, the conversation shows "You chose Save as playbook" once, and the Assistant works without a message from the person.
2. When that turn ends, then the playbook has a name, a purpose and at least one question it answers.
3. Given an analysis the person renamed before, then the playbook's name is that title and the header does not say "named by the Assistant".
4. After a reload the tag shows once and the turn's lines are unchanged.

## Constraints

- One way for a control to start a turn: share what Create report uses; no second mechanism.
- The control kind is a slug; the words on screen come from `controlWords.ts`.
- The Assistant's guideline is Markdown in `.agent/`; it scripts no wording and no steps. Tests depend on structure (the turn carries the control; the tool that writes the details was called), never on prose.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Publish as a control (epic 05, which reuses this).
- New playbook with a first message: it already is a turn.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `test`, `pnpm --filter @titration/assistant check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
