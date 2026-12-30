# Ticket 01 · The studio label

Feature: `report-studio-page` · Epic: `04-studio-frame` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` and `docs/modules/03-report/report-studio-page/brief.md` (S1, the first Acceptance statement, "Components from `@helios/ui`")
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/03-report/brief.md`, board R2 `docs/design/mockups/conversation-first/project/Report-Parts.dc.html` (the top bar) and the rule `.cv-studio` in `docs/design/mockups/conversation-first/project/conversation-first.css` (with the 4 px corner the standard rule gives it); `docs/design/mockups/conversation-first/gen/after_demo/block4.py` (`bar_title`) and `block1.py` (the same label reading "Playbook studio")
- `packages/ui/src/components/topbar/` (`topbar.tsx`, `topbar.stories.tsx`, `topbar.test.tsx`, `topbar.fixture.tsx`)
- `apps/web/src/shell/AppTopbar.tsx`, `apps/web/src/shell/Shell.tsx`, `apps/web/src/pages/conversation/ConversationPage.tsx` (how the report on the right is known from the address)

## Requirement

The top bar says which studio the person is in. `@helios/ui` gains the label of a studio for the top bar: a short text shown right after the page title, on the same line. It takes its text from the caller, so the playbook studio can use the same component with "Playbook studio". The web shows it with the text "Report studio" while a report is open on the right of a conversation, and not otherwise.

## Acceptance

1. Given a conversation with a report open on the right, the top bar reads the conversation's title and, right after it on the same line, the label "Report studio".
2. The label is drawn as on R2: small bold text (smaller than the title, weight 600) on a dark fill (the strong text colour as background, the page background as text colour), 4 px corners; it follows the light and the dark theme.
3. Given the report is closed (Close), or the person goes Back to the analysis, or the conversation has nothing or an analysis on the right, the top bar shows no label.
4. Given the report is opened again from its row in the conversation, or by its address, the label shows again.
5. `@helios/ui` exports the label; it has a story that shows it after a title with the texts "Report studio" and "Playbook studio", and a story with a long title, and a test that covers the text given and its place after the title.
6. Given a conversation title too long for the bar, the title is cut with an ellipsis and the label "Report studio" stays fully visible on the same line, before the tools of the bar.
7. A top bar without the label is drawn exactly as before.

## Constraints

- Rule 9 vocabulary: Assistant, Conversation; never "chat". Product copy exactly: "Report studio".
- Rule 10: the label is the one R2 draws, in the place R2 draws it; no other control, icon or tooltip is added to the top bar.
- No mocked data, no example data and no compared magic strings in product code: whether a report is open comes from the state the conversation page already has, not from a comparison of titles or texts.
- The label is a component of `packages/ui` (the fix for the gap "the label of a studio in the top bar"); the web does not draw its own.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Showing "Playbook studio" in the web's playbook studio (the component is ready for it; wiring it there belongs to the playbook studio).
- The page's width and scroll (ticket 02), the composer's lines (ticket 03).
- The report's header, its version line, Back to the analysis (`report-from-one-analysis`, built).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
