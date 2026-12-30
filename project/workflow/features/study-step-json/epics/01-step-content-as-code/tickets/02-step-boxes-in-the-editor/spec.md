# Ticket 02 · The boxes of a step use the code editor, read-only

Feature: `study-step-json` · Epic: `01-step-content-as-code` · Size: M · Depends on: `01-step-content-as-code/01-editor-wraps-long-lines`

## Read first

- `AGENTS.md` (rules 1, 2, 4, 9, 11, 12, 13, 20, 21)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/13-study/brief.md` (ST3, ST4 and the Decision log)
- `apps/web/src/pages/study/StudyQuestionSteps.tsx` (`StudyStepCode`, the only place the boxes are drawn)
- `apps/web/src/pages/study/studyQuestionView.ts` (`contentText` and its other callers: `writesTheAnswer`, `stepPreview`)
- `apps/web/src/pages/cds-hooks/HookPage.tsx` (how a read-only editor with a lazy engine is composed)
- `packages/ui/src/components/proposal/proposal.tsx` (a read-only editor frame whose body is a `CodeBlock`)
- `apps/web/src/shell/StudyQuestionPage.test.tsx`, and `apps/web/src/shell/TransformsNavigation.test.tsx` for how the engine is mocked in web tests

## Requirement

"What it sent" and "What came back" of the picked step are drawn in the product's code editor, read-only. JSON is formatted and coloured; anything else is text in the same frame.

What a box shows is decided in `studyQuestionView.ts`:

- **The wrapper of a tool result is opened.** A result is recorded as a list of blocks, `{ "text": "..." }` or `{ "json": ... }`, with or without a `type`. When every item of the list is such a block, the box shows what the blocks carry: the content of the only block, or the list of contents when there are several. Any other shape is shown as recorded.
- **A text that parses as a JSON object or array is JSON**, wherever it comes from: a block, what was sent, or an error. A text that parses as a lone number, word or string is text.
- **JSON is printed with an indent of two spaces.** Strings inside it are never opened further.
- **Everything else is text**, exactly as recorded: an answer, an error, a JSON cut short that no longer parses.

## Acceptance

1. Given a tool step whose input is an object, when it is picked, then "What it sent" shows it indented, one field per line, with field names, texts, numbers and literals told apart by colour.
2. Given a result recorded as one block whose text is squashed JSON, then "What came back" shows that JSON indented and coloured, with no `"text":` wrapper and no escaped quotes from it.
3. Given an error or an answer in words, then its box shows the words as recorded, with no colours, and long lines wrap.
4. The header of each box reads "JSON" or "Text" and has Copy. Copy puts on the clipboard exactly the content shown, folded parts included.
5. JSON can be folded and opened again. Picking another step shows that step's content with nothing folded, from its top.
6. Nothing can be typed in a box. The keyboard reaches Copy and the content, and leaves both with Tab.
7. A long line wraps; no box scrolls sideways. A box is as high as its content up to 320 px (`max-h-80`) and then scrolls inside itself, with its header in place.
8. A result of about 200,000 characters opens without freezing the page.
9. The caption stays above each box. A step with nothing sent or nothing back draws no box, as today.
10. The preview of a step in the lanes, the names of the steps and "What it thought" do not change.
11. All of it holds in the light and the dark theme.

## Constraints

- Visual only: no change in `services/`, in `assistant.contract.ts` or in the export of Study.
- The accessible names stay "What it sent", "What came back" and "What came back, the error".
- The engine is loaded lazily, as in the other pages. Give each box its own `documentId` (step and box), so folds and selection do not carry over.
- The rule "One code editor per page" has an exception here. Add one row to the Decision log of `docs/design/modules/13-study/brief.md` (issue #775, 2026-12-22): the product owner decided that what a step sent and got back is shown in the code editor, read-only, formatted, coloured, foldable and with Copy, that the wrapper of a result is opened, and that this page holds two editors. State there that the boards draw it in one colour.
- Pull request #784 changes the rows of Steps in the same file. Touch only what the boxes need.
- Tests: what each shape of content turns into (object, squashed JSON in a block, several blocks, unknown shape, plain text, broken JSON, lone number), and the page tests updated to the editor. No test of colours.

## Out of scope

- SQL, Python or page code inside a JSON field drawn in its own language (#780)
- Any formatter, in the browser or on the server
- Changes in `packages/ui`, the boards, `ROADMAP.md` or `ReportSource.tsx`

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass. The web tests read `@helios/ui/code` from its build: run `pnpm --filter @helios/ui build` first.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
