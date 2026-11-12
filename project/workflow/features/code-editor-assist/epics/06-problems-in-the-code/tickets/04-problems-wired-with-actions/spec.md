# Ticket 04 · Problems wired in the pages, with Change to and Fix with the Assistant

Feature: `code-editor-assist` · Epic: `06-problems-in-the-code` · Size: M · Depends on: `06-problems-in-the-code/02-diagnose-resources`, `06-problems-in-the-code/03-problems-component`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/design/modules/02-analysis/brief.md`, walkthrough point 5 "Code", "Patterns fixed here for every module" and the Decision log row of this feature
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `apps/web/src/pages/analyses/BlockDetail.tsx`, `apps/web/src/pages/transforms/TransformCode.tsx`, `apps/web/src/pages/cds-hooks/NewHook.tsx`
- `apps/web/src/services/analyses/index.ts` (add `diagnoseCode` next to `formatCode`)
- `apps/web/src/pages/analyses/` and `apps/web/src/shell/`: how "Ask to add" and the selection Ask start a turn of the Conversation about a block (feature `assistant-selection-ask`), and how the page knows whether the Assistant is enabled
- `apps/web/src/pages/analyses/analysis-tools.ts` (`read_analysis`, `set_block_code`)

## Requirement

Wire problems in the three editable editors. 500 ms after the last change of the code (and once when the code opens), the page calls `POST /code/diagnose` with the language and the code, plus the analysis and block ids in an analysis, and gives the answer to the editor; an answer for a text that is no longer the current one is dropped; while the code is unchanged no call is repeated. Errors of the call show nothing (problems are advisory). Actions per problem: when it carries a `replacement`, "Change to <replacement>" replaces the bare name in the code through the same path as typing; in an analysis, when the Assistant is enabled, "Fix with the Assistant" starts a turn of the Conversation about that block, the way Ask to add does, with the text "Fix this problem in <block title>: <message> (line N)". The Assistant's correction arrives through `set_block_code`, formatted, as an unsaved change. In Transforms and CDS Hooks only "Change to" can appear (and never does today, since no resource problem is reported there), so a problem there shows its message without the hint. Read-only editors ask for nothing.

## Acceptance

1. Changing a column name in a Query block to a misspelling shows, within two seconds of the last keystroke, the underline, the lane mark and "1 problem".
2. Ctrl+. on it offers "Change to <column>" and "Fix with the Assistant"; "Change to" restores the name and the problem disappears after the next check.
3. With the Assistant enabled, "Fix with the Assistant" opens the panel with a turn whose text starts with "Fix this problem in" and contains the message; with the Assistant disabled the action is absent.
4. Typing continuously for three seconds sends no diagnose request until 500 ms after the last keystroke (observed in the network log).
5. A Python syntax error in the Transforms workbench draft is underlined with its message and shows no "Ctrl+. for actions" hint.
6. Run block works while problems are shown.

## Constraints

- The app composes; no drawing in the app.
- Nothing blocks on problems: Run block, Save version and Format are never disabled by them.
- Vocabulary (AGENTS.md rule 9): the Assistant, a Conversation, Save version, transform, Organization; never "chat", "commit", "mapping", "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Explaining problems in plain words (the messages are the tools' own; decision 13).
- Problems in read-only views (Document, History).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; when `apps/web` is touched, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` too.
- Light and dark, keyboard reachable, focus ring from tokens; no hex, tokens only.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
