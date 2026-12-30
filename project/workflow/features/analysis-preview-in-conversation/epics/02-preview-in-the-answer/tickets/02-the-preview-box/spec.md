# Ticket 02 · The preview box in the answer

Feature: `analysis-preview-in-conversation` · Epic: `02-preview-in-the-answer` · Size: M · Depends on: `02-preview-in-the-answer/01-offer-a-part`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/analysis-preview-in-conversation/brief.md`, all of it; `docs/design/mockups/conversation-first/project/Proposed.dc.html`, `docs/design/mockups/conversation-first/project/Proposed-Two.dc.html`; the `px-prev` rules of `docs/design/mockups/conversation-first/project/conversation-first.css`
- `apps/web/README.md` (the frame), `apps/web/src/artifact-frame/` (`ArtifactFrame.tsx`, `frame/piece.tsx`, `frame/offer-source.ts`), `apps/web/src/pages/conversation/ReportFigure.tsx` (one part per frame, used today), `ConversationComposer.tsx`
- `apps/web/src/shell/AssistantAnswerView.tsx`

## Requirement

A waiting preview is a box in the answer, after the sentence it belongs to, as wide as the answer.

- **Head**, one line: the icon of the kind (table; the analysis icon for a number or a chart), the name in bold, cut with an ellipsis when long, and at the right `Table · not in the analysis yet`, `Number · not in the analysis yet` or `Chart · not in the analysis yet`.
- **Body**: the part drawn by what draws it on the page, with the data of the analysis and of the preview, at about two thirds of its size; at most 168 px high, fading at the bottom when taller; no scroll bar; nothing in it can be pressed.
- **Foot**, at the right, 28 px high each, in this order: the eye `See it full size`, disabled; the cross `Discard`; the primary button `Add to analysis`. The names of the first two are their tooltips, the disabled eye included.
- While the data is read the body shows the product's loader. If it cannot be read later (reopened), the body says `This preview could not be drawn.`, Add to analysis is off and Discard works.
- The line under the composer follows "Settled by logic" 13.

## Acceptance

1. The box, its head words, its body and its three controls are as above, compared with A14 and A17.
2. The numbers are those the Assistant gave and the analysis would show.
3. The eye is disabled and has its tooltip.
4. With one preview waiting in the latest answer the line under the composer is "An answer shows what can go in the analysis. It goes in when you add it."; with two or more, "Each preview is added or discarded on its own."; with none, the one of before.
5. After a later turn and after a reload the preview is still in its answer, with its controls.

## Constraints

- The box is a component of `packages/ui`; the part is drawn in the sandboxed frame, never outside it.
- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- What the eye opens
- What Discard and Add to analysis do (next ticket and epic 03)

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
