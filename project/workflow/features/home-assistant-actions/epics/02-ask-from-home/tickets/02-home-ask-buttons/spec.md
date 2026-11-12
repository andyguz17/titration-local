# Ticket 02 · Head Ask and row Ask on Home

Feature: `home-assistant-actions` · Epic: `02-ask-from-home` · Size: M · Depends on: `02-ask-from-home/01-attention-row-context`

## Read first

- `docs/modules/01-home/home-assistant-actions/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/home-assistant-actions/brief.md` (decisions that replace its stale parts)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/01-home/brief.md` ("Agent interactions"), artboards `docs/design/mockups/home/Home-Lead.dc.html` and the Home Ask artboards added on this branch (`Home-Ask-*.dc.html`)
- `apps/web/src/pages/home/HomeLanding.tsx`, `NeedsYou.tsx`; `packages/ui/src/components/page-head/page-head.tsx` (`PageHeadActions`), `packages/ui/src/components/attention-row/attention-row.tsx` (`AttentionRowAsk`)
- `apps/web/src/stores/assistant.ts` (`startAsking`, `askAbout`, `loadCatalog`), `apps/web/src/shell/currentPage.ts`, `apps/web/src/pages/analyses/AnalysisHead.tsx` (the head Ask pattern), `apps/web/src/shell/askAboutSelection.ts`, `apps/web/src/shell/AssistantConversation.tsx` (titles per selection kind), `AssistantComposer.tsx` (the token)

## Requirement

Home gets its two Ask controls. Ask in the page head opens the Conversation about the page: the composer token reads "Home". The Ask icon on a Needs you row, shown on hover and on keyboard focus, opens the Conversation about that row: the token is the row title, the starters title reads "Ask about this row", the note reads "Answers stay here.", and the three row starters come from the catalog. The row is handed over as an `attention-row` selection (id, title, and the excerpt with kind label, context text, action label and target path). Removing the token returns the Conversation to the page context. The row button keeps working as today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. On Home, the page head shows an `Ask` button; choosing it opens the panel and the composer shows the token `Home`.
2. Hovering or focusing a Needs you row shows an Ask icon labelled for assistive technology; choosing it opens the panel with the row title as the token and the title `Ask about this row`.
3. The starters under that title are "What is this?", "Why does it need me?", "What can I do about it?".
4. Sending "Why?" from a "Run failed" row yields an answer that names the analysis of that run.
5. With the Assistant unavailable both buttons are still shown and the panel explains why, as on other pages.
6. The row button (for example `Open run`) still opens its target.

## Constraints

- Reuse `PageHeadActions` and `AttentionRowAsk` from `@helios/ui`; no new component, no modal or popover.
- Build `@helios/ui` before checking in a browser: the web serves its `dist`.
- No per-kind logic in the page: every row hands over the same shape.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Plan, source (never feed), Organization.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Ask on Pick up where you left off or Coming up.
- Layout beside the panel (ticket 03).
- The note under "Ask about this page" (ticket 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
