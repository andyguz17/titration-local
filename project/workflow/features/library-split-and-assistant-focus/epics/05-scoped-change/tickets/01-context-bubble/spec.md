# Ticket 01 · The context bubble over the composer

Feature: `library-split-and-assistant-focus` · Epic: `05-scoped-change` · Size: S · Depends on: `04-auto-scroll/01-conversation-scroll`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/ui/SKILL.md`
- `AGENTS.md` rules 2, 9, 10, 13, 20
- `apps/web/src/pages/conversation/ConversationComposer.tsx` (l.120 `turnItemOf`, l.180 `send`)
- `apps/web/src/pages/conversation/ConversationPage.tsx` (l.65-125, `composerItem`)
- Boards with the bubble (after 01-design/01-boards), proposal board C1 and C3
- `packages/ui` composer component

## Requirement

Over the composer input a bubble shows what the next message is about, built from the same item `turnItemOf` sends: the kind icon and "On <label>" for an analysis, report, playbook or document open on the right; "On the conversation" with the conversation icon when nothing is open (not on Start, which has no conversation yet). Look A: accent-soft background, accent text, semibold, pill; it is not a button and has no ×. It follows what is open on the right at once. Sent messages show nothing extra. A long name is cut with an ellipsis.

## Acceptance

1. With an analysis open the bubble reads On <its name>; opening a report changes it to On <the report's name>; closing the right side shows On the conversation.
2. The label always equals what the message would send (same source as `turnItemOf`).
3. Start shows no bubble.

## Constraints

- Follow the boards exactly.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization; never chat, mapping, import, sync. The word Library never appears in what a person or the Assistant reads.
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Removing or changing the context from the bubble (decided: no ×).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `@helios/ui` when touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code. No test of colours, borders or CSS classes.
- Nothing committed; the report lists the files touched.
