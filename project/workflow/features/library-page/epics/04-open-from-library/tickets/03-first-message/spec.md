# Ticket 03 · The first message starts a conversation about the analysis

Feature: `library-page` · Epic: `04-open-from-library` · Size: M · Depends on: `04-open-from-library/02-open-analysis`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/library-page/brief.md` (decision 11)
- `apps/web/src/shell/useStartConversation.ts`, `apps/web/src/stores/assistant.ts` (`startConversation`: `createConversation` then `ask`), `apps/web/src/services/assistant/assistant.contract.ts` (`TurnContext`, `item.kind === "analysis"`), `apps/web/src/shell/useOpenAnalysis.ts`
- The `/library/:analysisId` page of ticket 02
- `services/assistant/README.md` (what the Assistant receives as page and item context)

## Requirement

On `/library/<id>`, sending from the composer or picking a suggestion starts a conversation about that analysis.

- The conversation is created as Start creates one (origin: the Library page, path `/library/<id>`, label "Library"), and the first turn carries the context `page` `/library/<id>` and `item` `{ id: <analysis id>, kind: "analysis", … }` in the shape the contract already defines, so the Assistant knows which analysis the question is about.
- As soon as the conversation exists the person is at `/conversations/<new id>?analysis=<analysis id>`: the same analysis stays open on the right without a flash of the empty panel, the question shows as the first turn, the answer streams as in any conversation.
- Picking a suggestion sends its text as the question.
- Later turns of that conversation keep the analysis as their item context while it is open on the right, as a conversation already does for its own analysis.
- If creating the conversation fails, the behaviour is the one Start has today (the question is kept, the failure is said the same way).
- Nothing is changed in the Assistant's instructions about how to answer.

## Acceptance

1. Sending a question on `/library/<id>` leads to `/conversations/<new>?analysis=<id>` with the analysis still shown.
2. The first turn's request carries the item context with the analysis id and kind "analysis" (test).
3. The new conversation appears in the Conversations page.
4. Picking a suggestion does the same with the suggestion's text as the question.
5. The Library row of that analysis still opens `/library/<id>` with a fresh invitation (a second opening does not reopen the conversation just made).

## Constraints

- Reuse `startConversation`; no second way of creating a conversation.
- No change to prompts, skills or tools of the Assistant.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Moving the analysis to the new conversation or changing which conversation "owns" it. Links from the analysis back to conversations.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
