# Ticket 01 · The panel, its header and the row

Feature: `analysis-artifact` · Epic: `05-panel` · Size: M · Depends on: `01-page-frame/04-product-parts`, `04-assistant-authoring/02-authoring-skill`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md` ("Conversation pages", "Client tools", "Stores", "Titration types")
- `docs/design/modules/02-analysis/brief.md` (walkthrough 1, 2 and 4, "Patterns fixed here", Decision log v2), `docs/design/modules/00-shell/brief.md` (points 2 and 4), `docs/design/modules/01-conversation/brief.md` ("Patterns fixed here")
- `docs/design/mockups/conversation-first/project/Artifact-Open.dc.html`, `Artifact-NoPlaybook.dc.html`
- `apps/web/src/pages/conversation/ConversationPage.tsx`, `src/shell/AssistantAnswerView.tsx`, `src/stores/assistant.turns.ts` (the link a finished tool carries), `src/shell/useConversationAddress.ts`
- `packages/ui/src/components/split/split.tsx` and the parts of `01-page-frame/04-product-parts`

## Requirement

Use cases: **OpenAnalysisBesideConversation**, **CloseAnalysis**.

The conversation page shows an analysis in `SplitArtifact` when its address carries `?analysis=<id>`; without it the conversation has the full width, as today. The address is the state: reload and the browser's back keep it.

- **Header** (`ArtifactHeader`): the analysis icon, the title, and the subtitle "Analysis · draft, not saved yet · made by the Assistant, no playbook", or "… · from the playbook <name>" when its origin is a playbook. Then Visual and Source, Save to Library, More and Close. Save to Library and More are disabled, each with a hint: "Saving arrives with the Library." and "Nothing here yet."
- **The row** (`ArtifactRow`): an answer whose turn created or changed an analysis ends with one row per analysis, from the link the tool returned, with the analysis' title. Its muted line reads "Analysis · open on the right" while that analysis is open and "Analysis" otherwise. Clicking it opens that analysis. The rows are there again when the conversation is opened another day.
- **Opening by itself**: while a turn runs, the first tool result that links to an analysis opens it on the right.
- **Close** removes it from the address; the conversation takes the full width.
- **The menu** collapses to its rail while an analysis is open and comes back when it closes, with the collapse the Shell already has.
- An id that does not exist, or belongs to another conversation, shows in the panel "This analysis does not exist." and the header's Close.
- While the panel is open the composer's placeholder is "Ask, or say what to change on the right" and what it sends names the open analysis as the item of the page, so the Assistant knows which one is meant.

The body of the panel is the place where `02-live-fill` puts the page.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a conversation and a page analysis of it, when `/conversations/<c>?analysis=<a>` is opened, then the panel shows the title, the subtitle "Analysis · draft, not saved yet · made by the Assistant, no playbook", Visual and Source, Save to Library, More and Close.
2. Given an analysis whose origin is the playbook "Tests Pending at Discharge", then the subtitle ends "from the playbook Tests Pending at Discharge".
3. Save to Library and More cannot be pressed and each says why.
4. Given Close is pressed, then the address has no `analysis` and no panel is shown; the browser's back shows it again.
5. Given `?analysis=` with an unknown id, or the id of another conversation's analysis, then the panel reads "This analysis does not exist."
6. Given the person asks for an analysis, then the panel opens by itself while the Assistant works, and when it finishes the answer ends with a row carrying the analysis' title and "Analysis · open on the right".
7. Given Close and then a click on the row, then the same analysis is open; after leaving the conversation and coming back the row is still there and opens it.
8. The panel, its buttons and the row are reachable by keyboard.

## Constraints

- Pages are library parts and store reads: no hand-written element, no hex, no custom CSS in the page (`ui` skill).
- Copy exactly as written; the artboards' wording where they agree ("draft, not saved yet").
- No modal, no popover, no card; the same layout with and without an analysis.
- Organization headers on every titration call through the existing client; no new client.
- The conversation column keeps its width of the split (Shell brief point 4).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The page inside the panel, the data line and the status beside the title (`02-live-fill`).
- Source (`08-source`).
- What Save to Library and More do (`analysis-versions`, pending rows 213 and 260).
- A list of analyses anywhere (`library-page`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
