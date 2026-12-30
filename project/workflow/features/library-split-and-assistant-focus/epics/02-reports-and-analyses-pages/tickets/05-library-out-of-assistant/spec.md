# Ticket 05 · No Library in what the Assistant reads or says

Feature: `library-split-and-assistant-focus` · Epic: `02-reports-and-analyses-pages` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/backend/SKILL.md`
- `AGENTS.md` rules 2, 9, 21
- `services/assistant/src/conversation/infrastructure/system-prompt.ts` (l.382, 461)
- `services/assistant/src/` (`saved-analyses.ts`, `which-saved-facts.ts`, `action-lines.ts`, `question-box.ts`), README
- `services/assistant/.agent/agents/assistant.md`, `.agent/README.md`, `.agent/skills/` (product/analysis-versions, tool-choice, analysis-page, analysis-writing, page-craft, analysis-runs, report-from-analysis, pages/page-conversation)
- `services/mcp/Titration/` (LibraryTools.cs, PageAnalysisVersionTools.cs, AnalysisRunTools.cs, PageReportTools.cs, PlaybookTools.cs), `services/mcp/Hfs/SqlRunRequest.cs`, `HfsClient.cs`, README
- `services/titration` texts that reach the Assistant or a person (error messages, OpenAPI descriptions); not routes or type names

## Requirement

Everything the Assistant reads (system prompt, agent file, skills, tool names' descriptions, tool results' wording, error messages titration returns to a person) names "Analyses" (the page of saved analyses) and "Reports" instead of the Library, and "Save" instead of "Save to Library". The Assistant never tells a person something is "in the Library"; it says it is on Analyses or Reports. Tool names that contain `library` are renamed only if a person can read them; MCP tool descriptions are rewritten. Follow `assistant-no-negative-history`: never tell the Assistant what used to exist.

## Acceptance

1. `grep -rniw library services/assistant/src services/assistant/.agent services/mcp` finds nothing a person or the Assistant reads (only internal identifiers, listed in the report).
2. Asked "where is the analysis I saved?", the Assistant answers naming Analyses and not Library.

## Constraints

- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization; never chat, mapping, import, sync. The word Library never appears in what a person or the Assistant reads.
- Tests check structure (tool calls, fields), never the Assistant's prose (rule 21).
- Do not rename titration routes or database tables.
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web app (04).
- Changing which tools exist.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- The workspace's check and test commands from its README are green.
- Structured logs with ids, no protected health information, no secrets.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
