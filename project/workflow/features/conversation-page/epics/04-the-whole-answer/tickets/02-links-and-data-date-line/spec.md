# Ticket 02 · Links inside the product and the data date line

Feature: `conversation-page` · Epic: `04-the-whole-answer` · Size: S · Depends on: `01-ui-parts/04-in-product-link`, `02-assistant-in-a-conversation/04-prompt-links-and-limits`, `03-start-and-conversation-page/04-conversation-page`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Behaviour": A single fact, Cannot answer; scenarios S3 and S4)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Settled by logic": The line under an answer, Cannot answer, "Worked for N s") and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/04-the-whole-answer/epic.md` (scenarios S2 and S3, "Notes for the tickets")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Composition", "Checks")
- `docs/design/modules/01-conversation/brief.md` ("Walkthrough and why" points 3 and 4; "Patterns fixed here": The Assistant links what it names)
- `docs/design/mockups/conversation-first/project/Quick-Fact.dc.html` (the line `cv-meta` under the answer) and `Cannot-Answer.dc.html` (links inside the answer's text)
- `docs/design/05-pending.md` row 244 ("How this was counted" opens the trace of steps)
- `apps/web/src/shell/AssistantAnswerView.tsx` and `AssistantAnswerView.test.tsx` (the answer and its sources line today), `apps/web/src/shell/AssistantTrace.tsx`, `apps/web/src/shell/trace.ts`, `apps/web/src/shell/InAppLink.tsx`
- `packages/ui/src/components/rich-text/rich-text.tsx` with the way to open links added by `01-ui-parts/04-in-product-link`; `packages/ui/src/components/source-line/source-line.tsx`
- `apps/web/src/stores/assistant.ts` (`openTraces`, `toggleTrace`), `apps/web/src/services/assistant/assistant.contract.ts` (`TurnSources`)
- The conversation page built by `03-start-and-conversation-page/04-conversation-page` in `apps/web/src/pages/conversation/`
- `apps/web/README.md` ("Layers", "Rules")

## Requirement

Links open inside the product. A link in an answer whose address starts with `/` opens its page in place: same tab, inside the frame, through the product's navigation, so Back returns to the conversation. A link to any other address keeps opening a new tab. The links the trace of steps shows and the links of the line under an answer open in place the same way.

The line under an answer reads "From your data · as of <data date> · How this was counted". The data date is the turn's data date, written as the line writes it today (local date and time to the minute, as on the artboard: `2026-10-06 04:12`). "How this was counted" opens and closes the same trace of steps that "Worked for N s" opens. The links to things of the product the line carries today stay in it.

When the turn has no data date, the line shows only "How this was counted" if the turn has a trace, or nothing at all. The line never shows while the Assistant is still answering, as today.

## Acceptance

1. Pressing a link in an answer whose address starts with `/` changes the address to that path in the same tab without loading the product again; the menu and the top bar stay; no new tab opens.
2. Back in the browser returns to `/conversations/<id>` with the thread as it was.
3. A link in an answer to another site opens in a new tab and the conversation stays where it is (unit test; the validation checks it when the Assistant writes such a link).
4. A link of a step in the trace, and a link of a thing in the line under an answer, open in place like 1 (unit tests).
5. Under an ended answer whose turn has a data date, the line reads "From your data · as of " followed by the data date and then " · How this was counted". The data date is written the way the existing sources line writes it today (the product's own date wording, in the browser's zone), not in a new format.
6. Pressing "How this was counted" opens the trace of steps of that turn; pressing it again, or pressing "Worked for N s", closes it: both controls drive one trace.
7. Under an ended answer whose turn has no data date, the line reads only "How this was counted" when the turn has a trace, and there is no line when it has none (unit tests).
8. The former wording "data as of" and a line that starts with it are gone from the conversation.

## Constraints

- The navigation is passed down from the shell: `AssistantAnswerView` gives `RichText` the product's navigation; `packages/ui` knows nothing of the router, and outside `shell/` nothing imports `react-router` (`apps/web/src/shell/boundary.test.ts`). Pages read stores and never call the HTTP client; services never import React.
- The rule is the address: starts with `/` navigates in place; anything else opens a new tab. No list of known pages, no rewriting of addresses.
- Copy is exactly "From your data", "as of" and "How this was counted", joined with " · " (rule 10). No other new copy.
- "How this was counted" opens the existing trace (`AssistantTrace`, open state in the `assistant` store); no second view of the steps (pending row 244).
- Compose `@helios/ui` parts (`RichText`, the source line parts); no hand-rolled markup.
- Vocabulary (rule 9): the Assistant, a conversation; never "chat".
- Tests guard the rules (rule 20): an in-product address never opens a new tab, another address never navigates the product, the line's three forms. Tests that assert the former wording are changed here, not kept.
- `apps/web/README.md` describes the line and how links open (rule 13).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `RichText`'s way to open links (`01-ui-parts/04-in-product-link`).
- What the Assistant links and how it words an answer it cannot give (`02-assistant-in-a-conversation/04-prompt-links-and-limits`; its judgement is never scripted).
- "Where does this come from?" on a number (`conversation-number-source`); a new drawing of what "Worked for N s" opens (pending rows 218 and 244).
- Suggestions (`04-the-whole-answer/01-suggestions-under-the-answer`); the queue (`04-the-whole-answer/03-queue-and-send-now`).
- The artifact and its row in the conversation (`analysis-artifact`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing new is logged; no answer text or address reaches a log.
- Nothing committed; the report lists the files touched.
