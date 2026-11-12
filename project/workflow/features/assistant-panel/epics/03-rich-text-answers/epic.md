# Epic 03 · Rich text answers

Feature: `assistant-panel` · Status: see `state.json`

## Goal

Answers read like a document. The component library renders an answer's Markdown, with tables and lists, sanitized inline HTML, coloured code blocks and links that open in a new tab, and puts the sources line at the end in the decided words. A person sees it in Storybook, and the Assistant panel uses exactly that rendering for every answered turn, ready for `assistant-connection`.

## Why this is one testable unit

Storybook shows a full answer from a fixed text: what is laid out, what is coloured, where links open and what never appears (a script tag) is visible without code. The panel's use of it is covered by its tests, since nothing answers yet in the app.

## Start

```sh
pnpm --filter @helios/ui storybook
```

Open: http://localhost:6006. Ready when: the Storybook sidebar lists the library's components.

## Scenarios

### S1 · Rich text renders

- Given: Storybook is open
- When: the person opens the story "Assistant answer · rich text"
- Then: a heading, a bulleted list and a table are laid out; a SQL block is colourised; under the answer the sources line reads "From run_01JA7Q… · de-identified sample · data as of 2026-10-06 04:12"

### S2 · Links and unsafe content

- Given: the same story
- When: the person clicks the link in the answer and reads the whole answer
- Then: the link opens in a new tab; no raw tag such as `<b>` or `<script>` is shown as text where Markdown or allowed HTML was meant; the script in the fixture did not run (no alert, nothing added to the page)

### S3 · The panel uses it

- Given: the web app's tests
- When: they run
- Then: an answered turn seeded in the assistant store renders through the same component, with its sources line

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-rich-text-component` | L | none | `RichText` in `packages/ui`: Markdown, sanitized HTML, `CodeBlock`, `Table`, safe links; dependencies stated in ADR 0012 |
| `02-answer-with-sources` | M | `03-rich-text-answers/01-rich-text-component`, `02-ask-and-unavailable/02-composer-and-context-chip` | The answer with its sources line in Storybook and in the panel |
