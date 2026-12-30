# Ticket 03 · `ask_person` carries the whole box

Feature: `assistant-question-box` · Epic: `01-question-box` · Size: L · Depends on: none

## Read first

- `docs/modules/01-conversation/assistant-question-box/brief.md` ("Contracts and data", "What each consumer passes", Planning notes)
- `docs/modules/02-analysis/assistant-asks-which-saved/brief.md` and `docs/modules/12-playbooks/playbook-publish-asks/brief.md` (what the two kinds of this ticket draw)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md` (decisions 3, 4, L1, L2, L3)
- `AGENTS.md` (rules 1, 2, 3, 9, 13, 15, 20, 21)
- `.agents/skills/backend/SKILL.md`, `services/assistant/README.md` (Questions, Turn record, telemetry), `services/assistant/.agent/README.md`
- `docs/decisions/0018-assistant-contract.md` (line 83: the `question` event, `waitingFor`, the resume body), `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `services/assistant/src/conversation/`: `tools/ask-person.ts`, `tools/ask-person.spec.ts`, `tools/index.ts`, `tools/accepted-plan.ts`, `tools/README.md`, `infrastructure/client-tools.ts` (`questionPause`, `responseTo`, `answerContent`), `infrastructure/strands-event-mapper.ts` (`answerOf`, `answeredStepOf`), `assistant-event.ts`, `turn.ts` (167-170, 206-212, 396), `send-turn/turn-recorder.ts`, `send-turn/send-turn.handler.ts` (`typedAnswer`), `waiting-turn-closer.ts`, `confirmation.ts`, `resume-turn/resume-turn.request.ts`, `resume-turn/resume-turn.handler.ts`, `assistant-telemetry.ts`, `infrastructure/answer-owed.ts`, `scripts/session-ledger.ts`
- Tests that hold today's shape: `infrastructure/strands-assistant-harness.spec.ts` (1651-1760), `turn-system-prompt.spec.ts`, `agent-library.spec.ts`, `agent-knowledge-files.spec.ts`, `prompt-flag-files.spec.ts:133`, `send-turn/send-turn.handler.spec.ts` (1606-1649), `resume-turn/resume-turn.handler.spec.ts` (576-641), `test/capabilities.e2e-spec.ts`, `scripts/session-ledger.spec.ts`
- Instruction files: `services/assistant/.agent/agents/assistant.md` ("Asking the person", 72-76), `.agent/skills/product/tool-choice/SKILL.md`, `analysis-options/SKILL.md`, `report-from-analysis/SKILL.md`, `analysis-writing/SKILL.md`
- `apps/web/src/services/assistant/assistant.contract.ts` (the web's copy of the contract), `apps/web/src/stores/assistant.question.ts`

## Requirement

One call of `ask_person` can carry everything the box draws, and one resume brings back one answer per question. The single-question shape is replaced, with no compatibility path: every consumer changes in this ticket (AGENTS.md rule 20).

What one ask carries:

- an optional kind (below); with no kind, a title and an optional short label for the right of the head (single question)
- one or several questions; per question: its words (optional when the title already asks), a line of why, and its answers
- per answer: a stable id, which is what comes back as the answer; its words; an optional second line; an optional note kind (`suggested` or `assumed`); whether it is set apart. At most one answer per question carries a note, and that one comes picked
- with no kind, an optional foot: its sentence, the name of the last button, one optional second action (id and words). An answer of the person's own is offered exactly when there is a foot (decision 3); the Assistant cannot ask for it without one

Kinds. A kind makes the product draw the fixed parts of a consumer's box, so the Assistant never writes them and cannot change them. The ask and the stored record carry the kind; the texts are the product's and are documented in the README. Two kinds exist; a later consumer adds its own.

| Kind | Drawn by the product | Given by the Assistant |
|---|---|---|
| `which-saved` | Title "Which one do you want to work on?"; label "N saved" from the count of rows; per row the name and the facts of the analysis (whose it is, version, date), filled from the analysis id; the set-apart row "New from the playbook" with the playbook's name and version; no foot; no own answer; composer placeholder "Or say which one in your own words" | The question and its why; per row the analysis id and the few words that set it apart; which playbook the new one would start from |
| `publish` | Title "Before I publish"; foot "Your answers become rules in the Guide."; quiet second action "Publish as it is"; "Next" before the last question; own answer offered; composer placeholder "Answer here, or pick an answer above" | The questions, each with its why and its answers; which answer it assumed; the name of the last button |

With no kind the composer placeholder is "Answer here, or pick an answer above".

What comes back: per question, either the id of an offered answer or the person's own words; or that the second action was chosen, with no answers. The tool's result to the model names each question with its answer (id and words) so it can act.

Kept as today: the turn pauses and survives a reload; text typed in the composer while a box waits reaches the Assistant as an answer (the web sends it per L1); a new turn or Stop closes it as "Not answered"; a question asked inside a Plan step still shows under its step and resumes that step; telemetry `wait` and the session ledger keep pairing pauses and resumes.

The turn record stores what was asked and what was answered, question by question, so an answered box can be drawn again as the bubble.

The guideline: "Asking the person" in `assistant.md` and the tool's description say what the box is for, what it can carry and what each kind is for. They give the purpose and the two outcomes (ask when a real doubt cannot be settled from the data; otherwise work, or propose a Plan for a large request, as today). They script no question, wording or sequence.

## Acceptance

1. An ask with two questions pauses the turn; `GET /conversations/{id}` returns the turn `waiting` with a `waitingFor` that holds the kind or the title, both questions, every answer with its id, and the foot with its second action when there is one.
2. `POST /conversations/{id}/turns/{turnId}/resume` with one answer per question (an id for one, own words for the other) resumes the turn; the tool result names both answers; the turn record holds each question with its answer.
3. A resume that names an answer id that was not offered, gives own words where no own answer is offered, or leaves a question without an answer, is refused with a stable error code and the turn stays waiting.
4. A resume with the second action and no answers is accepted and the tool result says which action was chosen.
5. An ask with two noted answers in one question, with a second action and no foot, with an unknown kind, or with a kind together with a title, a foot or a second action of its own, is refused as bad input to the model, as bad input is today.
6. An ask of kind `which-saved` whose rows carry analysis ids is stored with those ids as the answer ids; one of kind `publish` is stored with the id of the second action the product defines.
7. Text sent to `POST /conversations/{id}/turns` while a single-question box waits resumes it with that text as the answer, as today.
8. A question asked inside an accepted Plan step still resumes that step.
9. A new turn, or Stop, on a waiting box leaves it "Not answered".
10. `docs/decisions/0018-assistant-contract.md` is amended with the new shape and the kinds (and the stale `blockId` removed); `services/assistant/README.md` and `tools/README.md` describe them (the stale line 12 of `tools/README.md` corrected).

## Constraints

- No prompt text in TypeScript beyond the tool's description (`.agent/README.md`); instruction files stay under 150 lines.
- Tests are structural: the tool call, the typed fields, the events, the stored record. No test asserts the Assistant's prose (rule 21). Tests that assert the old description or shape are changed here, not kept.
- Limits stay explicit and validated at the edge with stable codes (lengths, number of questions and answers); state them in the README.
- No protected health information in logs or telemetry; log ids and counts only.
- `apps/web/src/services/assistant/assistant.contract.ts` and the web stores are changed only as far as needed to compile and keep the web tests green; the drawing, the product texts of each kind and the filling of the `which-saved` rows are ticket 04 and epic 03. State in the report exactly what was left for them.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Drawing the box in the web (ticket 04) and the parts of `@helios/ui` (tickets 01, 02).
- When the Assistant asks which saved analysis and what it does with the answer (epic 03; the client tool is `open_saved_analysis`, epic 02); what Publish asks and does (epic 05).
- `confirm_plan` and `offer_options`: unchanged.
- Reading a waiting box from outside its conversation (`assistant-question-waiting-mark`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
