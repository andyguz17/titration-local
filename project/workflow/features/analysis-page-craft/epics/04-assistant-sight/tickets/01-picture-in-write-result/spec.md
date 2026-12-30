# Ticket 01 · The write's result carries a picture of the page

Feature: `analysis-page-craft` · Epic: `04-assistant-sight` · Size: M · Depends on: `02-server-page-check/03-assistant-drives-renderer`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `services/assistant/src/conversation/infrastructure/page-check.ts` (`withCheck`), `turn-session-storage.ts` (`saveSnapshot`), `model-history.ts`
- `services/assistant/src/providers/model-provider.ts`, `providers/anthropic/`, `providers/openai/`, `src/config/app-config.ts`
- `docs/decisions/0041-assistant-model-providers.md`; the SDK's `ImageBlock` in a tool result

## Requirement

When the model provider declares image input, the result of a write of an analysis carries, after the text of `check` and `next`, a picture of the settled page as image blocks: the whole page at the check's width, cut into tiles a model reads without shrinking them, at most 6 tiles (a longer page is said to be cut, in the text). `ModelProvider` declares whether its configured model takes images: yes for Anthropic and OpenAI by default, no for OpenRouter unless configuration says so. With no image input the result is the text alone. When the session is saved each image block is replaced by one text line; a picture is never logged, traced, sent to the web or stored.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With Anthropic configured, the telemetry line `assistant.page_check` of a check has `pictureTiles` of 1 or more and `pictureBytes` above 0.
2. With a provider that declares no image input, `pictureTiles` is 0 and the turn completes.
3. No stored session row of the assistant's database contains base64 image data after a turn that wrote an analysis.
4. The stream to the web carries no image data.
5. A failed render (nothing to photograph) sends no picture and the check's text says so.

## Constraints

- Images are stripped once, at save, never from the history already sent in the turn (prompt cache, ADR 0020).
- `passed` never depends on the picture.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Guidance on what to do with the picture (ticket 03).
- A picture of an analysis the turn did not write.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
