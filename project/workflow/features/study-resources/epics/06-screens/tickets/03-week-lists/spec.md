# Ticket 03 · The first page: one list of what needs attention, and what was made and used

Feature: `study-resources` · Epic: `06-screens` · Size: M · Depends on: `05-open-flags/02-reads-carry-flags`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/13-study/brief.md`
- `apps/web/README.md`, section "Study page"
- `apps/web/src/pages/study/` (every file) and `apps/web/src/services/assistant/assistant.contract.ts` (the Study types)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/proposal/project/Study.dc.html`
- `apps/web/src/pages/study/StudyPage.tsx`, `StudyWeek.tsx`, `StudyConversationsTable.tsx`, `studyView.ts`, `apps/web/src/stores/study-period.ts`

## Requirement

"Needs attention" becomes one list as on the board: no groups, no row "Everything", only kinds found in the period, in the order the read gives, the flag in the colour of its urgency, the mark "Agent" or "By hand" on kinds not found by a rule, the count of kinds in the heading, "Show everything" in the heading while one is picked, the key of the three colours and one line with how many Conversations an agent has reviewed and when the last (left out when none). Picking a kind works as picking an insight today and, for a kind found by an agent or by hand, the panel says who found it. Under the panel a switch, "Conversations" (open at first) and "What it made and used": the four figures and the two groups "Made by the Assistant this week" (the words follow the period picked) and "Already there, used this week", each row with kind, name, where it came from or when it was made, the Conversations that used it as a bar and a number, uses, tool time and what was flagged. The list picked is in the address and survives a reload. A row opens the page of that view or calculation (ticket 04).

## Acceptance

Observable statements; the validator checks them from the outside.

1. No heading "Urgent", "Watch" or "Note" and no row "Everything" in "Needs attention"; no row with a count of 0.
2. Picking a kind shows "Show everything"; pressing it clears the pick.
3. "What it made and used" lists the view made in the precondition under the first group; a reload keeps the list picked.
4. With no agent review in the period the line about reviews is not shown.

## Constraints

- Whole lists, no cap.
- The period picked (Today, 7 days, 30 days) applies to both lists.
- Words on screen and in files: Study, Conversation, question, step, view, calculation, SQL query, SQL view, flag. Never "turn", "cycle", "trace", "request", "chat", "resource" as a label on screen (the boards say "What it made and used").
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The page of one view.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/web test`). No test asserts colours, borders, classes or copy.
- `pnpm --filter @titration/web check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
