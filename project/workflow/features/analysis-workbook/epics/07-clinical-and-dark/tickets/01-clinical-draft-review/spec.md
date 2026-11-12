# Ticket 01 · Clinical draft marker and review

Feature: `analysis-workbook` · Epic: `07-clinical-and-dark` · Size: M · Depends on: `03-editor/02-blocks-and-outputs`, `01-analyses-service/06-clinical-draft-commands`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 10; `docs/design/05-pending.md` rows 56, 57, 83
- `docs/design/mockups/analysis/Workbook-Clinical.dc.html`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, Decisions 2, 3, 5; section Contract (`ClinicalDraft`, the two commands)
- `apps/web/src/pages/analyses/`, `apps/web/src/stores/analyses.ts`, `apps/web/src/services/analyses/index.ts`
- `packages/ui/src/components/clinical-draft/clinical-draft.tsx` (`ClinicalDraft`, `ClinicalDraftText`, `ClinicalDraftFlag`, `ClinicalDraftReview`, `ClinicalDraftProvenance`, `ClinicalDraftActions`)

## Requirement

A block whose `clinicalDraft` is not null renders as drawn in `Workbook-Clinical.dc.html`, and the two review actions are saved at once:

- List row: the meta line reads "Clinical draft · needs review" or "Clinical draft · changes requested" in the warn colour and weight, replacing the summary (an unsaved edit on the same block keeps "Unsaved changes" first: the marker moves to the detail flag only).
- Head: the tag "N clinical draft(s)" already drawn by epic 03 counts both states.
- Detail: the flag next to the label with the same text; the prose in the muted draft colour (`ClinicalDraftText`, contrast as pending row 56 and 57 require: use the token, never a hex); under it the provenance band (`ClinicalDraftProvenance`): needs-review: "✦ Drafted by the assistant from <sourceDocument> · accepted by <acceptedBy> · <date in the 2026-10-07 style>" with the actions Request changes and Approve (`ClinicalDraftActions`, Approve primary); changes-requested: "Changes requested by <requestedBy> · <date in the 2026-10-07 style> · ✦ Drafted by the assistant from <sourceDocument>" with Approve only.
- Approve calls the store's `approveClinicalDraft(blockId)`; Request changes calls `requestClinicalDraftChanges(blockId)`; both replace the open analysis with the answer and keep `draftCode`; busy state on the pressed button; a failure shows the page notice. No role check: both buttons show for everyone (Decision 2), through the guard of the next ticket once it exists.
- The Document shows the draft's prose in the muted colour with the flag text under the section heading, no actions (reading only), as the artboard's reading of clinical drafts implies for the Document.

## Acceptance

1. Given the seeded analysis, then row 1 reads "Clinical draft · needs review" in amber, the head "1 clinical draft", the detail flag the same text, the paragraphs muted, the band with the provenance sentence and the two buttons.
2. Given Request changes pressed, then row, flag and band read "changes requested", the band says "Changes requested by Maya Okafor · <today's date>", only Approve remains, the head still "1 clinical draft"; a reload keeps it.
3. Given Approve pressed, then the row shows no amber text (no meta, as a commentary with no summary), no flag, no band, the paragraphs in the normal colour, no head tag; a reload keeps it; `GET /analyses/<id>` has `clinicalDraft` null on block 1.
4. Given an unsaved edit on block 1 before approving, then the row reads "Unsaved changes" and the detail flag "Clinical draft · needs review"; after Approve the edit is still there.
5. Given the Document before approving, then the first section's prose is muted with the text "Clinical draft · needs review" under its heading and no buttons.

## Constraints

- `@helios/ui` clinical draft parts only; the warn pair and the muted draft token; no hex.
- Texts exactly: "Clinical draft · needs review", "Clinical draft · changes requested", "Request changes", "Approve", "Drafted by the assistant", "Changes requested by".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A note or task behind Request changes; creating a draft; roles.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: page tests for the three states of row, flag and band, the Document rendering, and the store commands keeping `draftCode`.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
