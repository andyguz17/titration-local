# Ticket 04 · A link in an answer that opens inside the product

Feature: `conversation-page` · Epic: `01-ui-parts` · Size: S · Depends on: none

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Behaviour", The answer and Cannot answer; "Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Scope": links in an answer open inside the product) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/01-ui-parts/epic.md` (S4, "Notes for the tickets")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Procedure for a UI change", "Component library", "Composition", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md`
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" point 4 and "Patterns fixed here" (The Assistant links what it names)
- Artboard `docs/design/mockups/conversation-first/project/Cannot-Answer.dc.html` (links inside the sentences of an answer) and `conversation-first.css` (`.cv-text a`)
- `packages/ui/src/components/rich-text/` (`rich-text.tsx`, `rich-text.stories.tsx`, `rich-text.test.tsx`, `rich-text.incremental.test.tsx`, `rich-text.samples.ts`), `packages/ui/src/code.ts` (where `RichText` is exported), `packages/ui/README.md`

## Requirement

`RichText` takes a way to open links from its caller, `onNavigate`. With it, a link whose address is inside the product (it starts with one `/`, for example `/data/sources`) is drawn as a link, does not open a new tab, and a press on it hands the address to the caller's navigation instead of loading a page. Any other address (another site, `mailto:`, an address that starts with `//`) keeps opening a new tab without handing over the page, as today. Without `onNavigate` every link behaves as today.

## Acceptance

1. `RichText` accepts `onNavigate` and stays exported from `@helios/ui/code`.
2. With `onNavigate`, pressing a link to `/data/sources` calls it once with `/data/sources`; the press does not load a page, and the link does not ask for a new tab. A unit test named `RichText > hands an in-product link to the caller and never opens a new tab` covers it.
3. With `onNavigate`, a link to another site in the same answer still opens a new tab without handing over the page, and `onNavigate` is not called for it. A unit test named `RichText > keeps opening a link to another site in a new tab` covers it.
4. An address that starts with `//` is another site. A unit test named `RichText > treats an address that starts with two slashes as another site` covers it.
5. Without `onNavigate` every link opens a new tab: the existing test `RichText > opens links in a new tab without handing over the page` still passes.
6. Storybook has the story "Code/RichText › In-product link" (`InProductLink`): one answer with a link inside the product and a link to another site, both drawn as links; pressing the first reports the navigation, with its address, in the Actions panel and the page does not change; the second opens a new tab.
7. An answer that is still arriving keeps being drawn block by block: every test of `rich-text.incremental.test.tsx` still passes.
8. `packages/ui/README.md` says that `RichText` hands in-product links to `onNavigate`.
9. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- The library does not know the router: it calls back with the address and nothing else. Only the shell of `apps/web` imports `react-router` (ADR 0013).
- An in-product link stays a real link with its `href`, reachable with the keyboard, and keeps the look `RichText` gives every link.
- The sanitizer stays as it is: `javascript:` links and handlers are still dropped before anything is drawn, and the existing tests for it pass unchanged.
- Rule 2: `RichText` has other consumers (`apps/web`, the stories of the Assistant parts); list in the report the ones checked. None of them changes in this ticket.
- Rule 20: the tests guard the rule that an in-product link never opens a new tab and that other addresses still do, not markup.
- The existing story file is tagged `inferred`; the new story follows the file. No design-system `preview.html` exists for `RichText`, so no fidelity fixture is required; say so in the report.
- Rule 9: the Assistant, a Conversation, a Plan; never "chat".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Passing the product's navigation to `RichText` from the conversation page, and the links of the trace (`04-the-whole-answer/02-links-and-data-date-line`).
- How the Assistant writes addresses (`02-assistant-in-a-conversation/04-prompt-links-and-limits`).
- `RichTextWriter` and `MarkdownSource`, which are other parts. Any change in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and says that no fidelity fixture applies.
