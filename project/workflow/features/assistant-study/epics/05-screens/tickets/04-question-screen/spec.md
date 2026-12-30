# Ticket 04 · The screen of one question

Feature: `assistant-study` · Epic: `05-screens` · Size: M · Depends on: `05-screens/03-conversation-screen`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 13, 19, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `docs/design/modules/13-study/brief.md` and its boards `docs/design/mockups/conversation-first/project/Study.dc.html`, `Study-Conversation.dc.html`, `Study-Question.dc.html`
- `apps/web/src/shell/AssistantTrace.tsx`, `shell/trace.ts` (how steps are named for a person today)
- `packages/ui/src/components/code-editor/code-block.tsx` (what was sent and what came back)

## Requirement

Add `/study/<conversation>/<question>` as the boards `Study-Question` and `Study-Question-Agent` draw: the path back to the Conversation and to Study; what was asked and by whom; its four figures; a line for each finding of the question with its urgency; the lanes over time with every step numbered, a lane for each agent the Assistant handed work to; the list of steps in order; and the picked step with what the Assistant thought just before, what it sent and what came back, a failure marked. Pointing at a step previews it. Earlier step and Later step walk the question. A step is named in the person's words: "The Assistant thinks", "The Assistant thinks again", the tool's name, "Checks the page it wrote", "The Assistant writes the answer". The picked step is in the address.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Opening a question shows its steps in the lanes and in the list, numbered alike.
2. Picking a tool step shows what was sent and what came back.
3. Later step moves to the next step and the address changes.
4. A step with no thinking returned says "The model returned no thinking for this step".
5. A question whose tool failed shows the failed step marked, and its finding in the line above the chart when a rule flags it.

## Constraints

- Copy uses the brief's words: question, the person waited, the Assistant thinks, using a tool, Conversation, Organization. Never turn, cycle, trace, request, chat or tenant on a screen.
- Content is shown as stored, in the code block; long content scrolls inside its box.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Editing or replaying anything.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; no test of colours, borders, shadows or class names.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no mocked data or examples in product code.
- Nothing committed; the report lists the files touched.
