# Ticket 01 · The page of a Conversation shows what it made and used

Feature: `study-resources` · Epic: `06-screens` · Size: M · Depends on: `03-reads/01-conversation-resources`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/13-study/brief.md`
- `apps/web/README.md`, section "Study page"
- `apps/web/src/pages/study/` (every file) and `apps/web/src/services/assistant/assistant.contract.ts` (the Study types)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/proposal/project/Main.dc.html`, `Study-Conversation-Picked.dc.html`, `Study-Conversation-Flagged.dc.html` (or the same boards in `docs/design/mockups/conversation-first/project/` once ticket `01-design-and-decisions/01-study-boards` is done)
- `apps/web/src/pages/study/StudyConversationPage.tsx`, `studyConversationView.ts`, `apps/web/src/stores/study-conversation.ts`

## Requirement

Under the chart and its breakdown, full width, the section "What it made and used" as on the boards: a line with the counts; on the left the row "Everything, in order" and the groups "Made here" and "Already there" (kind, name, status in words or the flag "Never used", where it came from, and the squares of the questions it was touched in); on the right the moments in order under each question (step, verb, words, note, seconds or "failed"), each a link to that step on the page of its question. Picking a row leaves only its moments, says "Not touched in this question." under the others, shows the reason when it is flagged, what it is (read-only, in the code editor of the product, with the moment it is from) and the link "Across all Conversations". The pick is in the address (`thing=<key>`) and survives a reload. A Conversation that touched nothing shows the section with "Made and used nothing." and no lists. The insight "Made a view and never used it" picks that view. The contract types of the web gain the new fields.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The section lists the view the Assistant made under "Made here" and at least one under "Already there".
2. Picking a row changes the address, reduces the list on the right to its moments and shows what it is; a reload keeps it.
3. Clicking a moment opens the page of its question with that step picked.
4. A Conversation with no tool use shows "Made and used nothing."
5. A deleted Conversation shows the section as before.

## Constraints

- List and detail; no cards, no modals, no popovers for content.
- Whole lists: no cap, no "first N".
- Loading, empty and error follow the states the page has today.
- Words on screen and in files: Study, Conversation, question, step, view, calculation, SQL query, SQL view, flag. Never "turn", "cycle", "trace", "request", "chat", "resource" as a label on screen (the boards say "What it made and used").
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- "Copy a review request" and the marks of who found a flag: ticket `05-flags-on-screen`.
- The page of one view: ticket `04-resource-page` (until it exists the link "Across all Conversations" is built by that ticket, not shown here).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/web test`). No test asserts colours, borders, classes or copy.
- `pnpm --filter @titration/web check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
