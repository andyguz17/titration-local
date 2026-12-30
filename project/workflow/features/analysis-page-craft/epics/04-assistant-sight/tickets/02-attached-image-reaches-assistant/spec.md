# Ticket 02 · An image the person attaches reaches the Assistant itself

Feature: `analysis-page-craft` · Epic: `04-assistant-sight` · Size: M · Depends on: `04-assistant-sight/01-picture-in-write-result`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `services/assistant/src/conversation/infrastructure/document-reader-tool.ts`, `system-prompt.ts` (lines on documents of the turn), `reader-citations.ts`
- `docs/modules/01-conversation/conversation-documents/brief.md`, pending rows 219 and 256 of `docs/design/05-pending.md` (what may be attached; documents stay in their Conversation)
- `services/titration/Titration.Domain/Documents/DocumentRules.cs`

## Requirement

An image (PNG, JPEG, GIF, WebP) attached to a message is given to the Assistant itself as an image in that turn when the provider declares image input, so it can use it as a reference for a page. Other documents, and images with a provider that takes none, keep going through the document reader as today. The image is subject to the same rule as a picture: replaced by a text line when the session is saved, never logged.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With an image attached and the message `Make this analysis look like the attached reference`, the telemetry of the turn's first model call counts one image in its input.
2. A PDF attached is still read only through the document reader.
3. With a provider that takes no images the turn completes and the image is read through the document reader.
4. No stored session row contains the image's bytes after the turn.

## Constraints

- The limits of `DocumentRules` and of the provider still apply; an image over the provider's limit is refused with the existing wording.
- The system prompt stays identical on every turn: the image travels in the turn's message.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Opening a web address the person names.
- Keeping references between Conversations.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
