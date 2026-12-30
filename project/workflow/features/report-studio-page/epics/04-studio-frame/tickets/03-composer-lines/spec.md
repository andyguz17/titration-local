# Ticket 03 · The composer's lines

Feature: `report-studio-page` · Epic: `04-studio-frame` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` and `docs/modules/03-report/report-studio-page/brief.md` (S1, the Acceptance statement "Moving a block or taking it out never changes the analysis, and the line under the composer says so")
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/03-report/brief.md`; board R2 `docs/design/mockups/conversation-first/project/Report-Parts.dc.html` (the composer); `docs/design/mockups/conversation-first/gen/after_demo/block4.py` (`placeholder=` and `fine=` of R2 and R4)
- `apps/web/src/pages/conversation/composer-placeholder.ts` and `composer-placeholder.test.ts`, `ConversationComposer.tsx` (the placeholder, the lines under the box, `ComposerItem`), `ConversationPage.tsx` (the report open on the right as the composer's item)
- `packages/ui/src/components/composer/composer.tsx` (`ComposerInput`, `ComposerFootnote`)

## Requirement

While a report is open on the right, the composer of the conversation says what can be asked of a report. Resting (no turn running, no question of the Assistant waiting), its placeholder reads "Say what the report should say, or what to add from the analysis", and the line under the box reads "A report is made from one analysis. It changes only what the report shows, never the analysis." With the report closed, or an analysis or a playbook on the right, the composer reads as it does today.

## Acceptance

1. Given a report open on the right and no turn running, the placeholder of the composer is exactly "Say what the report should say, or what to add from the analysis".
2. Given a report open on the right, the line under the composer's box reads exactly "A report is made from one analysis. It changes only what the report shows, never the analysis." and it is the only line there (R2 draws nothing else); "Every change you ask for becomes a new version." does not show with a report open.
3. Given the report is closed, or the person goes Back to the analysis, neither text shows; with the analysis open the placeholder is the one built for an analysis.
4. Given a turn is running with the report open, the placeholder is the one built for that moment ("Add something while it works"); when the turn ends the report's placeholder is back.
5. The placeholder's rule is covered by a test of `composer-placeholder`: a report open and resting gives the report's line, and every other moment keeps its own.

## Constraints

- Rule 9 vocabulary: Assistant, Conversation; never "chat". Product copy exactly as quoted above, character for character.
- Rule 10: two lines of text in the places R2 draws them; no new control in the composer.
- No mocked data, no example data and no compared magic strings in product code: the report being open comes from the item the composer already receives, not from a comparison of texts.
- With a report open the line under the composer is exactly and only the one quoted. The placeholders of other moments (a turn running, a question waiting, an answer to choose) and the lines shown with an analysis or the playbook studio on the right stay as built.
- These lines are for the person. Nothing here tells the Assistant how to answer.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- What the Assistant is told about the studio (epic 07, ticket `02-studio-context-and-skill`).
- The suggestions under an answer and the chips R2 draws in the conversation.
- The label in the top bar (ticket 01), the page's width and scroll (ticket 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; `pnpm --filter @helios/ui check` and `test` too if `@helios/ui` was touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
