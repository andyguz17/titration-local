# Ticket 01 · Rich text component

Feature: `assistant-panel` · Epic: `03-rich-text-answers` · Size: L · Depends on: none

## Read first

- `docs/modules/00-shell/assistant-panel/brief.md` (sections "Scope", "Components from `@helios/ui`": Rich text gap)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-panel/brief.md` (decisions 2 and 6)
- `docs/decisions/0012-helios-ui-component-library.md` (stack; "Read-only code uses Shiki")
- `AGENTS.md` (rules 1, 2, 3, 4, 10, 13)
- `.agents/skills/ui/SKILL.md` (library gaps, fidelity checks, Storybook)
- `packages/ui/package.json`, `packages/ui/src/code.ts` (the `@helios/ui/code` entry), `packages/ui/src/index.ts`
- `packages/ui/src/components/code-editor/code-block.tsx`, `packages/ui/src/components/table/table.tsx`
- `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (lines 8 to 12: `AssistantAnswer` styles plain elements rendered from Markdown)

## Requirement

`packages/ui` exports a `RichText` component that turns a Markdown source string into a document:

- Markdown with GitHub extensions (tables, task and bulleted lists, strikethrough, autolinks) through `react-markdown` and `remark-gfm`.
- Inline HTML parsed with `rehype-raw` and then sanitized with `rehype-sanitize`, using its default (GitHub) schema: `script`, `style`, `iframe`, event-handler attributes and `javascript:` URLs never reach the page. Sanitizing runs after raw parsing.
- Fenced code renders through `CodeBlock` with the fence's language (SQL, JSON, TypeScript and every language `CodeBlock` supports; an unknown or missing language renders as plain text in the same block).
- Tables render through the library's `Table` parts.
- Links render with `target="_blank"` and `rel="noopener noreferrer"`.
- No `dangerouslySetInnerHTML`.
- Exported from `@helios/ui/code`, next to `CodeBlock` (it depends on Shiki), not from the root barrel.

The four dependencies (`react-markdown`, `remark-gfm`, `rehype-raw`, `rehype-sanitize`) are added to `packages/ui/package.json` at exact current versions, and ADR 0012 gains one line in its decision naming them and why, edited in place with a log line (rule 4).

Storybook: a story file for `RichText` with a story "Kitchen sink" (heading, list, table, SQL fence, inline code, link, allowed inline HTML such as `<b>`) and a story "Unsafe input" (a `<script>` tag, an `onerror` image, a `javascript:` link) that renders safely.

## Acceptance

1. Unit tests render `RichText` and assert: a heading, a list and a table element exist; a SQL fence renders through `CodeBlock`; a link has `target="_blank"` and `rel="noopener noreferrer"`; `<b>` renders as bold; `<script>`, `onerror` and `javascript:` are absent from the output.
2. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green; existing fidelity checks still pass.
3. Storybook shows "Kitchen sink" laid out and colourised and "Unsafe input" without any alert or raw script.
4. ADR 0012 names the four dependencies.

## Constraints

- The library depends on nothing else in the monorepo (ADR 0012).
- Vocabulary (rule 9) in story names and fixtures; fixture text holds no real patient data.
- Do not change `apps/web` in this ticket.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the four named here without stating it in the report.

## Out of scope

- Streaming partial Markdown; the answer composition with sources (ticket 03-02); math or diagrams.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched and the exact dependency versions.
