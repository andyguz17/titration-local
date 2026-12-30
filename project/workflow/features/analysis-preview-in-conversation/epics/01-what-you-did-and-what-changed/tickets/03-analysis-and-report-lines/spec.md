# Ticket 03 · The lines of analyses and reports move to the list

Feature: `analysis-preview-in-conversation` · Epic: `01-what-you-did-and-what-changed` · Size: M · Depends on: `01-what-you-did-and-what-changed/01-tag-and-list`, `01-what-you-did-and-what-changed/02-kept-with-the-conversation`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/ui/SKILL.md`
- `docs/modules/01-conversation/conversation-turn-summary/brief.md`
- `apps/web/src/shell/savedVersionLines.ts`, `ReportStartedLines.tsx`, `AssistantConversation.tsx`, `AssistantAnswerView.tsx`; `apps/web/src/pages/conversation/reportVersionSentence.ts`; `apps/web/src/services/analyses/index.ts`

## Requirement

In every conversation beside an analysis or a report, what a turn changed is one list, the last thing of the turn: after the answer and after the suggestions. It appears when the turn ends. The grey lines that said it are gone. The lines, in the order things happened:

| What happened | Line |
|---|---|
| The analysis was made | `Analysis made · Version 1` |
| A later version | `<its change sentence> · Version N`; with no sentence, `Version N` |
| A version made from an earlier one | `<its change sentence> · Version N, made from version M` |
| A version of a report | `<its change sentence> · Version X of the report`, and `, made from version Y` when it was |
| A report was started | `Report started from` and the analysis's name as today's link, then ` · version N` |
| Saved to the Library by the Assistant, in the turn | `Saved to the Library` |

A turn that changed nothing has no list. Lines come from the stored versions and turns, as today, so they are the same when the conversation is opened again.

## Acceptance

1. The turn that makes an analysis ends with exactly one list, with the line "Analysis made · Version 1".
2. A turn that changes the analysis ends with one list that holds the change and "Version 2".
3. With suggestions in the turn, the list is under them.
4. A turn that only answers has no list.
5. After a reload the lists are the same.
6. No grey line of a version, a report or the Library is drawn between turns or paragraphs.

## Constraints

- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- Saved to Library pressed by the person (ticket 05)
- The playbook lines (ticket 04)
- One row per added part (epic 03)
- Status texts of a turn: stopped, failed, "Creating your report…", the foot of a Plan

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
