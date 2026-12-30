# Ticket 02 · "Open a different one" brings the question

Feature: `assistant-question-box` · Epic: `03-asks-which-saved` · Size: S · Depends on: `03-asks-which-saved/01-which-one-question`, `02-saved-analysis-opens/03-opened-line-and-composer-line`

## Read first

- `docs/modules/02-analysis/assistant-asks-which-saved/brief.md` ("From Open a different one", S8)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md` (L9; pending row 365 in `docs/design/05-pending.md`)
- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20, 21)
- `.agents/skills/ui/SKILL.md`, `services/assistant/.agent/README.md`
- `apps/web/src/services/assistant/assistant.contract.ts` (`TurnControl`), `apps/web/src/pages/conversation/useCreateReport.ts` (`useControlRequest`), `apps/web/src/shell/turnControl.ts`, `apps/web/src/shell/controlWords.ts`, `apps/web/src/shell/AssistantConversation.tsx` (the tag of a turn started by a control)
- What `02-saved-analysis-opens/03-opened-line-and-composer-line` built: the line "Opened <name>, … on version N · Open a different one" in `apps/web/src/shell/TurnChangedList.tsx` and `savedVersionLines.ts`, with `ChangedLink` from `@helios/ui`
- `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md` (how a control kind is told to the Assistant), `services/assistant/README.md` (controls)

## Requirement

Open a different one: the link at the end of the line "Opened …" starts a turn of the Assistant through a control of the page, the way Create report does. The conversation shows the tag "You chose Open a different one" on the person's side in the place of a typed message, and the Assistant brings the question of ticket 01, "Which one do you want to work on?", for the question that opened the analysis: every saved analysis that fits, the one that is open included (L9), and "New from the playbook". The turn carries the open analysis as its item, so the Assistant knows which one is open. Picking a row opens that analysis in the place of the open one, as ticket 01 does.

What the control means is told to the Assistant in its Markdown files as a fact and an outcome (the person asked to work on another saved analysis for the same question; ask which one), with no fixed words.

The link does nothing while a turn runs in the conversation, as the other controls.

## Acceptance

1. Given an analysis opened by a free question, when the person chooses "Open a different one", then a turn starts with the tag "You chose Open a different one" and no typed message of the person is drawn for it.
2. The turn pauses on the box titled "Which one do you want to work on?"; its rows include the analysis that is open on the right and every other saved analysis that fits, and "New from the playbook" is set apart.
3. While that box waits, the analysis already open stays open on the right.
4. Picking another saved row opens that analysis on its latest version with today's data; the Library shows no new analysis and no new version.
5. With only one saved analysis for the question, the box still shows, with that one row and "New from the playbook".
6. While a turn runs, choosing the link starts nothing.
7. After a reload the tag and the answered bubble are still in the conversation.

## Constraints

- The tag's words come from `controlWords.ts` and `turnControl.ts`; the control kind is a slug added to `TurnControl`, with its entries in both total records. No second mechanism to start a turn.
- "Open a different one" is the `ChangedLink` of the line, composed from `@helios/ui`; no hand-rolled link or button in `apps/web`.
- The Assistant's words are its own (rule 21); tests depend on the control kind of the turn and on the ask that follows, never on prose.
- Vocabulary of AGENTS.md rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The line "Opened …" itself and where it shows: `02-saved-analysis-opens/03`
- The question, its rows and what picking does: ticket 01
- Marking the open analysis among the rows: not drawn (pending row 365); it is a row like the others

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `test`, and `pnpm --filter @titration/assistant check` and `test`, are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
