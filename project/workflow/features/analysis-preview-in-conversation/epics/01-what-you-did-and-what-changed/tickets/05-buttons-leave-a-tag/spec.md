# Ticket 05 · The buttons that change something leave a tag

Feature: `analysis-preview-in-conversation` · Epic: `01-what-you-did-and-what-changed` · Size: M · Depends on: `01-what-you-did-and-what-changed/03-analysis-and-report-lines`, `01-what-you-did-and-what-changed/04-playbook-lines`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/ui/SKILL.md`
- `docs/modules/01-conversation/conversation-turn-summary/brief.md`
- `apps/web/src/pages/conversation/AnalysisPanel.tsx`, `useCreateReport.ts`; `PlaybookPublish.tsx`; `apps/web/src/services/assistant/`

## Requirement

A button of the product that changes something leaves, when it worked, the tag `You chose <the words of the button>` on the person's side, followed by the list of what it changed. It is placed after the last turn there was when it was pressed, and it is recorded with `RecordConversationAction`, so it stays as history.

| Button | Tag | List |
|---|---|---|
| Save to Library | `You chose Save to Library` | `Saved to the Library` |
| Save as playbook | `You chose Save as playbook` | the line of ticket 04 |
| Publish, in each of its forms | `You chose` and the words on the button pressed | the published line of ticket 04 |
| Create report | `You chose Create report` | the turn it starts ends with its own list (ticket 03) |

- Create report starts a turn that already keeps its control: the tag opens that turn and comes from there, with no second record.
- One thing is said once: a line that belongs to a press is not repeated as a line of the turn before it. Saving or publishing by asking the Assistant leaves no tag, only the line in its turn.
- A press that failed leaves no tag and is told as today. When the change worked and only its record failed, the change stands, the person is not told it failed, and the line still shows.

## Acceptance

1. After Save to Library: the tag, then one list with "Saved to the Library", which appears once in the conversation.
2. After a reload both are in the same place.
3. Create report: "You chose Create report" opens the turn, and the turn ends with its list.
4. The tag cannot be pressed.
5. A press that fails leaves no tag.

## Constraints

- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- A tag for choosing an option, answering a question, a suggestion or Try again
- Controls that change nothing (tabs, filters, Close)

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
