# Ticket 01 · RichText reprocesses only what changed

Feature: `web-responsiveness` · Epic: `01-conversation-stays-responsive` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 2, 3, 9, 10, 13)
- `.agents/skills/ui/SKILL.md` (a component bug is fixed in `packages/ui` with its fidelity check)
- `docs/modules/00-shell/assistant-panel/brief.md`, scope (line 23) and "Rich text" (line 52)
- `docs/decisions/0012-helios-ui-component-library.md`
- `packages/ui/src/components/rich-text/rich-text.tsx` (lines 51-58 and 85-117), its tests and `rich-text.samples.ts`
- `packages/ui/src/components/code-editor/code-block.tsx` (lines 126-145) and `highlight.ts` (lines 104-139)
- GitHub issue #124

## Requirement

`RichText` is given a text that grows by appending (a streamed answer). Today every render parses the whole text again and every code fence is highlighted again, so the cost grows with the square of the length. When the ticket is done, rendering `RichText` with a text that extends the previous one reprocesses only the trailing part that changed: top-level blocks that are already complete keep their rendered output untouched, and a code fence that is closed is highlighted once. Rendering again with the same text does no Markdown work at all. The rendered result for any given text is identical to today's.

## Acceptance

Each statement is covered by a test in `packages/ui/src/components/rich-text/rich-text.incremental.test.tsx` whose title is the quoted text.

1. "renders the same output as before for every sample": for every sample in `rich-text.samples.ts` and for a new sample `longNumberedAnswer(300)` (300 lines "1." to "300."), the DOM equals the DOM produced by one non-incremental render of the full text, also after feeding the text in 50 growing prefixes.
2. "re-rendering with the same text parses nothing": a second render with an identical string triggers zero Markdown parses.
3. "appending text leaves completed blocks untouched": after appending to a text of N complete top-level blocks, the DOM nodes of the first N-1 blocks are the same node objects as before.
4. "a closed code fence is highlighted once": a text with one closed fence followed by 20 appended paragraphs calls the highlighter once for that fence.
5. "work per append does not grow with the length": the number of top-level blocks parsed for one appended line is the same at 30 lines as at 300 lines of `longNumberedAnswer`.
6. `longNumberedAnswer` is exported from `rich-text.samples.ts`.

## Constraints

- No visible change: same markup, same sanitising (`rehype-raw` + `rehype-sanitize`), same GFM tables, same `CodeBlock` and `Table` components. No new prop is required from callers; a streamed fence that is still open keeps today's look.
- Tests count work (parses, highlighter calls, node identity); none asserts elapsed time.
- Fix in `packages/ui` only. No new dependency unless the report states it and the lockfile is updated.
- Follow the existing structure of the workspace; do not introduce a new pattern without stating it in the report.

## Out of scope

- Any change in `apps/web`.
- Virtualising long answers or long Conversations.
- Richer highlighting or editor help (#106, #115).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
- `pnpm --filter @helios/ui fidelity -- --all` is green.
