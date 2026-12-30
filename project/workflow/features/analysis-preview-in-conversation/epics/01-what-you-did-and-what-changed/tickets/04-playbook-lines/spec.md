# Ticket 04 · The lines of the playbook studio move to the list

Feature: `analysis-preview-in-conversation` · Epic: `01-what-you-did-and-what-changed` · Size: M · Depends on: `01-what-you-did-and-what-changed/01-tag-and-list`, `01-what-you-did-and-what-changed/02-kept-with-the-conversation`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/ui/SKILL.md`
- `docs/modules/01-conversation/conversation-turn-summary/brief.md`, S3; `docs/design/mockups/conversation-first/project/Studio-Publish-Answered.dc.html`
- `apps/web/src/shell/PlaybookPublishedLine.tsx`, `PlaybookDraftLine.tsx`, `AssistantConversation.tsx`; who still uses `ThreadStatus`

## Requirement

The lines of the studio become lines of the list, at the place they have today:

| What happened | Line |
|---|---|
| A new playbook was started | `Making a new playbook` |
| Started from an analysis | `Making a playbook from <title>` |
| Published and installed | `Published for <Organization> and installed · version <N>` |
| Published, data missing | `Published for <Organization> · version <N> · not installed: your data is missing <n> thing(s)`, with the link `See it in Playbooks` |

The row that opens the draft stays as it is. `ThreadStatus` has no user left after this ticket and ticket 03: whichever of the two lands last removes it from `packages/ui`.

## Acceptance

1. Starting a playbook from an analysis shows "Making a playbook from <title>" as a line with a check, and the row that opens the draft.
2. After Publish, the published line is in a list, with the version.
3. The lines are the same after a reload.
4. No component draws a grey system line in a conversation any more.

## Constraints

- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- The words "You chose ..." (ticket 05)
- What Publish asks for (`playbook-publish-asks`)

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
