# Ticket 01 · No automatic save: section text stays as unsaved changes

Feature: `report-assistant` · Epic: `01-unsaved-changes` · Size: M · Depends on: none

## Read first

- `docs/modules/03-report/report-assistant/brief.md` (the feature brief; its decisions bind this ticket)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 15)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/03-report/brief.md` (v4): "Patterns" (Saving is the person's), "States" (Unsaved changes), Decision log 2026-11-12 item 2
- `docs/design/mockups/report/Editor.dc.html`, `Plan-Done.dc.html` (the section head with "Unsaved changes")
- `apps/web/src/pages/reports/useSectionAutosave.ts`, `SectionDetail.tsx`, `SectionWriting.tsx`, `SourceView.tsx`, `ReportDocument.tsx`, `document-source.ts`, `report-format.ts` (`sectionMeta`), `ReportHead.tsx`
- `apps/web/src/stores/reports.ts` (`changeText`, `saveText`, `unsavedText`), `apps/web/src/services/reports/index.ts`
- `apps/web/src/pages/analyses/BlockDetail.tsx` (how a block head shows "Unsaved changes"), `apps/web/README.md`
- Tests to adapt: `apps/web/src/pages/reports/SectionWriting.test.tsx`, `SourceView.test.tsx`, `ReportDocument.test.tsx`, `apps/web/src/stores/reports.test.ts`

## Requirement

Report stops saving section text by itself. Text written in a section, in Visual or in Source, is held by the page as an unsaved change for as long as the report stays open in the tab. Every view of the report shows the text as the page holds it: the section in Visual and Source, the meta of its row in the Sections list (numbers, tables, figures of the current text), and the Document. A section with unsaved text carries the head of an Analysis block with the status "Unsaved changes". "Save version" stays disabled with "Later"; no save control is added.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a report in the Editor, when the person types in a section, then within one second the section head reads "Unsaved changes" and the browser has sent no `PUT` to `/reports/{id}/sections/{sectionId}`; minutes later it still has sent none.
2. Given unsaved text in two sections, when the person switches between them, between Visual and Source, and between Sections and From the run, then each section still shows its own text.
3. Given unsaved text, when the person opens Document, then the Document shows that text in its section; back in the Editor the text is still there.
4. Given a number placed with `=` from From the run, then it shows as a placed number and the section row counts it, exactly as before this ticket.
5. Given unsaved text, when the page is reloaded, then the section is "Empty": `GET /reports/{id}` never held the text.
6. No "Saving", "Saved" or other automatic-save wording remains on the Report pages.

## Constraints

- The head is the block head Analysis uses for "Unsaved changes" (kind and status on the first line, the title below), from `@helios/ui`; do not hand-roll it.
- The section update endpoint and its client function in `apps/web/src/services/reports` stay as they are, with their tests: issue #210 wires them to a save control. Code that existed only to save by itself (the timer, its status texts) is removed, not disabled.
- A token the run does not offer is shown as the page shows it today before a save; add no new validation.
- State in the report every consumer of the removed code you found (AGENTS.md rule 2).
- One standard with Analysis: reuse what Analysis already has (component, hook, tool shape, wording pattern); when it lives inside `pages/analyses`, move it to a shared place and keep Analysis working, never copy it.
- The Assistant gets nothing a person does not have: no endpoint, check or state that exists only for it.
- Vocabulary: Assistant, Conversation, Plan; never "chat". No protected health information, tool input, tool result or text in any log.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A save control or a "Save" action (issue #210).
- The question on leaving (ticket `02-leave-guard`).
- Any change in `services/titration`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
