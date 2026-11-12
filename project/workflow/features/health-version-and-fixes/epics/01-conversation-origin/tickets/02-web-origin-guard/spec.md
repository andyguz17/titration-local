# Ticket 02 · The list tolerates a Conversation without an origin

Feature: `health-version-and-fixes` · Epic: `01-conversation-origin` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 15)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/00-shell/assistant-panel/brief.md` (the All conversations list, "where it was started")
- `apps/web/src/shell/AllConversations.tsx` (the row meta that reads `conversation.origin.label`, around line 88) and `apps/web/src/shell/AllConversations.test.tsx`
- `apps/web/src/services/assistant/assistant.contract.ts` (`ConversationSummary.origin`) and `apps/web/src/stores/assistant.types.ts`

## Requirement

All conversations never crashes because of one row. When a Conversation arrives without an origin, its row is still rendered: it falls in the "Elsewhere" group (it did not start on this page) and its second line says only the turn count (for example "3 turns"), without the " · " separator and without a page name. Every other row is unchanged. The web type for the origin states that the server may omit it (`origin: PageRef | null`), so the compiler forces the guard wherever the origin is read.

## Acceptance

1. Given a list with one Conversation whose `origin` is `null` and two with origins, when All conversations renders, then three rows are shown, the origin-less one under Elsewhere with a meta of only its turn count, and no error page appears.
2. Given the existing tests, when the suite runs, then "groups rows by origin page" and "writes the meta with the origin page" still pass unchanged.
3. A unit test named exactly `renders a Conversation without an origin under Elsewhere with only its turns` exists in `apps/web/src/shell/AllConversations.test.tsx` and passes.

## Constraints

- No new component; a one-line guard where the origin is read, plus the type change and its consequences (`ensureRemote` in the assistant store only runs for local Conversations, which always have an origin; keep that invariant explicit with a guard, not a cast).
- Vocabulary: Conversation (rule 9). Copy for the meta stays "N turns" / "1 turn" as it is today.
- No change to the Assistant service.

## Out of scope

- An error boundary or `errorElement` in the router.
- Changing how rows are grouped.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
