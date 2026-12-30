# Ticket 01 · One option drawn alone

Feature: `assistant-options-carousel` · Epic: `02-options-in-conversation` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20, 21)
- `docs/modules/02-analysis/assistant-options-carousel/brief.md` (the decided behaviour; every text the product draws is under Behaviour)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-carousel/brief.md` (decisions table)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- `apps/web/src/pages/conversation/AnswerPreview.tsx` (`usePreviewPage`, `PreviewPart`), `FigureWaiting.tsx`
- `apps/web/src/artifact-frame/preview-page.ts` (`pageWithPreview`), `useArtifactFrameHost.ts`, `frame/main.tsx`, `frame/offer-block.tsx` (`OptionBody`, `OptionBoundary`)
- `apps/web/src/stores/page-calculations.ts`, `page-analysis.ts`, `page-frame.ts` (the choices of the page the panel reports), `assistant.preview.ts` (`offeredCalculations`)

## Requirement

A part of the web app that draws one option of an offer alone, outside the page of the analysis, the way a preview of an answer is drawn today: in the artifact frame, with the page of the analysis as its scope, the calculations the analysis has and the ones the offer brings.

- It draws the same thing at the size its place gives it, so it serves the large option and the small drawing. Whether a small drawing is the same frame drawn smaller or a frame of its own is the implementer's choice, stated in the report; a box with twelve options must stay usable.
- **The choices of the page.** The option follows the choices the person has made in the analysis (period, hospitals, services and any other the page has): it is first drawn with the choices in use and it is drawn again when one changes. A preview of an answer gains nothing here.
- **While it is read** it shows the loader of a preview. **When it cannot be drawn** (the analysis cannot be read, the code throws, the frame fails or hangs) it shows "This piece could not be shown" in its place, and the other options are not affected.
- Nothing inside a small drawing can be pressed or reached with the keyboard.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With options waiting, the large option in view shows a drawing made with the data of the analysis (it is inside a frame `artifact-frame.html`).
2. Changing a choice of the analysis in the panel while options wait draws the option in view again with that choice.
3. An option whose code throws shows "This piece could not be shown" where its drawing would be, and the other options draw.
4. A unit test covers: the choices of the page reach the option; a failed option does not fail the others.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"). Every text the person reads is the one the feature brief gives, word for word.
- The boards are followed strictly for layout, controls, states and the texts the product draws; the drawings, the names of the options and the Assistant's sentences on them are examples (rule 21). Never style, force or test the inside of a drawing.
- No test of looks: no assertion on colours, borders, shadows or class names.
- No mocked data, no examples and no magic strings in product code; reuse what exists.
- No timer or threshold to hide a loader.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Where the options are shown and what a tick does (ticket 02).
- The option at full size in the analysis (epic 03).
- Previews of an answer: their behaviour does not change.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
