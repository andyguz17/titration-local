# Ticket 01 · The tag and the list, as components

Feature: `analysis-preview-in-conversation` · Epic: `01-what-you-did-and-what-changed` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/ui/SKILL.md`
- `docs/modules/01-conversation/conversation-turn-summary/brief.md`, "Behaviour" and "Acceptance"; `docs/design/mockups/conversation-first/project/Chat-Look.dc.html` and `docs/design/mockups/conversation-first/project/Proposed-Kept-A.dc.html`; `docs/design/mockups/conversation-first/project/conversation-first.css`, the rules `px-acted` and `px-done`
- `packages/ui/src/components/thread-status/` (the line it replaces), `packages/ui/README.md`

## Requirement

Two components in `packages/ui`, exported and with a story each.

- **What the person did**: one line of text on the person's side (right), 12 px muted, hairline outline, 4 px corners, no fill, no shadow. It is text, not a control.
- **What changed**: a list under a hairline, 12 px on a 16 px line, muted, a green check at the start of each line. It is named "What changed" for assistive technology. A line is text that may hold a name in bold and one action at its end, after " · ": a link to a place, or a button drawn as a link (Take it out), which can be busy or absent. An empty list draws nothing, hairline included.

## Acceptance

1. A story shows the tag with "You chose Publish"; clicking it does nothing and it takes no keyboard focus.
2. A story shows a list of two lines, one with a name in bold and an action.
3. The list is exposed as a list named "What changed"; the checks are hidden from assistive technology.
4. A list with no lines renders nothing.

## Constraints

- Tokens only; both themes.
- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- Using them in the conversation
- Removing `ThreadStatus`

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
