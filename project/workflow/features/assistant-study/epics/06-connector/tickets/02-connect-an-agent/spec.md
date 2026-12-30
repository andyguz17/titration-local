# Ticket 02 · "Connect an agent" on Study

Feature: `assistant-study` · Epic: `06-connector` · Size: S · Depends on: `06-connector/01-connector-endpoint`, `05-screens/02-study-page`

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 13, 19, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/13-study/assistant-study/brief.md`
- `docs/design/modules/13-study/brief.md` and its boards `docs/design/mockups/conversation-first/project/Study.dc.html`, `Study-Conversation.dc.html`, `Study-Question.dc.html`
- `docs/design/mockups/conversation-first/project/Study.dc.html` (the button in the head of the page)

## Requirement

The button "Connect an agent" in the head of Study opens, in place, the address of the connector at this installation (the page's own origin followed by `/api/assistant/study/mcp`) with Copy, and three short steps to add it to an agent as a connector. It says the connector only reads. It closes with the same button. `services/assistant/README.md` documents the connector and its four tools.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Clicking "Connect an agent" shows an address that ends in `/api/assistant/study/mcp` and starts with the address of the page.
2. Copy puts that address on the clipboard and says "Copied".
3. Clicking the button again hides it.

## Constraints

- Copy uses the brief's words: question, the person waited, the Assistant thinks, using a tool, Conversation, Organization. Never turn, cycle, trace, request, chat or tenant on a screen.
- In place, never a modal or a popover.
- The steps name no product version and no menu path that can change: "add a connector with this address".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Connecting on the person's behalf.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; no test of colours, borders, shadows or class names.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no mocked data or examples in product code.
- Nothing committed; the report lists the files touched.
