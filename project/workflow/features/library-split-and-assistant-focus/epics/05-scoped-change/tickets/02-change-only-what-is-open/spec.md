# Ticket 02 · The Assistant changes only the item in view

Feature: `library-split-and-assistant-focus` · Epic: `05-scoped-change` · Size: L · Depends on: `05-scoped-change/01-context-bubble`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/backend/SKILL.md`
- `AGENTS.md` rule 21
- `services/assistant/src/conversation/infrastructure/system-prompt.ts` (l.102 `itemLines`)
- `services/assistant/src/conversation/turn.ts` (l.111-130, 379)
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md` (l.11, 35-45)
- `services/mcp/Titration/PageAnalysisTools.cs`, `PageReportTools.cs`, `PlaybookDraftTools.cs`
- `docs/decisions/0018-assistant-contract.md` (l.93 `context.selection`)

## Requirement

First reproduce: one conversation with five analyses that each have a table with a Name column, one open; send "remove the name column"; record which tools were called and why the item already in the context was not enough (write it in the report). Then fix it with context and tools, not with rules per phrase: the turn context says plainly that the open item is what the message is about and that a change applies to it unless the person names another item or asks for all; the write tools of analyses, reports and playbook drafts state that a change goes to the item in view unless the person said otherwise. With nothing open and more than one item the request could mean, the Assistant asks which one (with its existing question box). A queued message keeps the item it was sent with (verify, already true).

## Acceptance

1. With five analyses sharing a column and one open, "remove the name column" makes a new version of the open one only.
2. "Remove the name column from all of them" changes all five.
3. With nothing open and several analyses, the Assistant asks which one before changing anything.
4. Tests assert tool calls and the turn context, never prose.

## Constraints

- assistant-judgement-not-scripted; assistant-no-negative-history.
- No server-side refusal of other ids (naming another must still work).
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Several things open on the right (#412).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- The workspace's check and test commands from its README are green.
- Structured logs with ids, no protected health information, no secrets.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
