# Ticket 01 · The page tool formats what the Assistant writes

Feature: `code-editor-assist` · Epic: `03-assistant-deliveries-formatted` · Size: M · Depends on: `02-code-service-format/02-format-endpoint`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/` the ADR "Code service" written by ticket `01-design-fold/01-code-service-adr`
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `apps/web/src/pages/analyses/analysis-tools.ts` (`set_block_code`, `read_analysis`, `save_version`) and its tests
- `apps/web/src/stores/analyses.ts` (`setDraftCode`)
- `apps/web/src/services/analyses/index.ts` and `apps/web/src/services/titration/` (generated client; `pnpm --filter @titration/web generate`)
- `services/assistant/.agent/agents/assistant.md` (how the Assistant uses `set_block_code`) and `services/assistant/.agent/skills/blocks/analysis-chart/SKILL.md`
- `docs/design/05-pending.md` row 114

## Requirement

When the Assistant calls the page tool `set_block_code`, the web sends the code and the block's language to `POST /code/format` and writes the formatted answer into the draft; the person's own typing path (`setDraftCode` from the editor) is untouched. A web service function `formatCode(language, code)` wraps the endpoint and is the only caller of it in `apps/web`. When the service answers `syntax_error`, the code is written as delivered and the tool result tells the Assistant, in one sentence, that the code was not formatted and why (message and line); when it answers `unsupported_language` (a Commentary block), the code is written as delivered with no remark; when the service is unavailable, the code is written as delivered and the tool result says it was not formatted. The tool result of a formatted delivery says nothing about formatting. Add one sentence to `services/assistant/.agent/agents/assistant.md` where `set_block_code` is described: the page formats the code it receives, so the Assistant does not lay it out itself and does not rewrite it to "fix" the layout. Update the examples in `analysis-chart/SKILL.md` only if they are still single-line when this ticket runs: write them indented.

## Acceptance

1. With the Assistant enabled, asking for a chart block and approving the plan leaves a chart block whose code, read through the editor, has one property per line.
2. A unit test shows `set_block_code` calling the format function with the block's language and writing its answer; the editor's own change handler never calls it.
3. A unit test shows that a `syntax_error` answer writes the delivered code unchanged and returns a tool result containing "not formatted".
4. Typing in the editor and saving stores exactly what was typed.

## Constraints

- Formatting happens at the door, never at Save version and never while a person types (ADR "Code service").
- The web talks to titration only, never to another service for this.
- Vocabulary (AGENTS.md rule 9): the Assistant, a Conversation, Save version, transform, Organization; never "chat", "commit", "mapping", "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- The MCP tools (ticket 02).
- A Format button (epic 04).
- Any change to how proposals or unsaved changes are shown.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; when `apps/web` is touched, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` too.
- Light and dark, keyboard reachable, focus ring from tokens; no hex, tokens only.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
