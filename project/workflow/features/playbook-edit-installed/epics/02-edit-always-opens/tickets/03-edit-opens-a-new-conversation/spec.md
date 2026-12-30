# Ticket 03 · The pencil opens a new conversation when the original was deleted

Feature: `playbook-edit-installed` · Epic: `02-edit-always-opens` · Size: S · Depends on: `01-edit-and-remove/01-head-controls`, `02-edit-always-opens/02-move-to-a-new-conversation`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-edit-installed/brief.md`, "Decisions of 2026-12-16" first
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/playbooks/PlaybookDetail.tsx`, `apps/web/src/stores/playbook-draft.ts` (`startNew` is the pattern: make the conversation, take it away when the rest fails), `apps/web/src/stores/assistant.ts` (how a conversation the service does not know is recognised), `apps/web/src/shell/useOpenPlaybook.ts`, `apps/web/src/shell/useConversationStudio.ts`
- Tests: `apps/web/src/shell/PlaybooksInstall.test.tsx`, `apps/web/src/shell/ConversationStudio.test.tsx`

Paths and names were read on `origin/main` on 2026-12-16, before #644 was merged; where #644 moved something, follow what is there now.

## Requirement

Pressing the pencil of a playbook whose conversation the assistant answers 404 for makes a new conversation, moves the playbook to it and opens the studio there: its analyses as tabs, its changes, and an empty conversation beside it. Any other playbook opens as before, in the conversation it has.

- The pencil is off from the press until the studio opens, so two presses make one conversation.
- When it cannot be done, the person stays on the playbook, and under its head, where "Not removed" shows today: "Not opened" with "The studio could not be opened. Try again." Pressing the pencil again tries again. A conversation that was made and not used is taken away.
- When it is not known whether the conversation exists (any answer other than found or 404), no conversation is made: the same "Not opened" shows.
- The next time, the pencil opens the conversation made now.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With the original conversation deleted, the pencil opens the studio with every analysis of the playbook and an empty conversation.
2. Coming back and pressing it again opens that same conversation.
3. With the original conversation there, the pencil opens it; no conversation is made.
4. A failure leaves the person on the playbook with "Not opened".

## Constraints

- Never make a conversation unless the assistant answered 404 for the one the playbook has.
- Update rows 304 (a playbook whose conversation was deleted) and 355 of `docs/design/05-pending.md`.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- The address of a deleted conversation typed or kept by the person: it says the conversation does not exist, as today.
- A history of conversations (#652). Any message of the Assistant about the new conversation.

## Definition of done

- Tests guard the new rules; none pins looks or copy alone. Tests that pinned the old behaviour are changed or removed here and listed in the report with the reason.
- `pnpm --filter @helios/ui check`, `test`, `build` (when `packages/ui` changed) and `pnpm --filter @titration/web check`, `test` are green.
- READMEs and doc comments that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
