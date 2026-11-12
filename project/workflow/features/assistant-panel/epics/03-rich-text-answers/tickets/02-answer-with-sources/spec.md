# Ticket 02 · Answer with sources

Feature: `assistant-panel` · Epic: `03-rich-text-answers` · Size: M · Depends on: `03-rich-text-answers/01-rich-text-component`, `02-ask-and-unavailable/02-composer-and-context-chip`

## Read first

- `docs/modules/00-shell/assistant-panel/brief.md` (sections "Outcome", "Contracts and data", scenario S4)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-panel/brief.md` (decision 6)
- `docs/design/modules/00-shell/brief.md` ("Patterns fixed here for every module": every data answer carries its sources)
- `docs/design/mockups/shell/Assistant-Tabs.dc.html` (answer, table, sources line "From run_01JA7Q… · de-identified sample · data as of 2026-10-06 04:12")
- `docs/design/05-pending.md` row 38 (data-mode words: "de-identified sample", "data as of", "live data"; never "import" or "sync")
- `AGENTS.md` (rules 1, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (`AssistantAnswer`, `AssistantSources`), `packages/ui/src/components/source-line/source-line.tsx`, the `RichText` from ticket 03-01
- `apps/web/src/stores/assistant.ts` (Turn `answer`, `sources`, `status`), the turn rendering from ticket 02-02

## Requirement

An answered turn renders its answer body through `RichText` inside `AssistantAnswer`, followed by the sources line through `AssistantSources` and `SourceLine`, as the library draws them. The line is built from the turn's `sources`: "From <run>", "<data mode>", "data as of <date time>", joined by " · ", each part omitted when absent and the line omitted when `sources` is `null`. Data modes use the words of pending row 38.

- `packages/ui`: a story "Assistant answer · rich text" next to the existing assistant turn stories, showing a question, an answer whose Markdown holds a heading, a bulleted list, a table, a fenced SQL block, an inline link and a `<script>` attempt, and the sources line "From run_01JA7Q… · de-identified sample · data as of 2026-10-06 04:12". If `AssistantAnswer`'s plain-element styles and `RichText`'s output conflict, the fix is in `packages/ui` with the fidelity check of the answer kept green.
- `apps/web`: the turn view renders turns with status `answered` this way. Nothing in the app produces such a turn yet; a component test seeds one through the store.

## Acceptance

1. The story shows the laid-out heading, list and table, a colourised SQL block, a link opening in a new tab, the sources line in the exact words above, and no raw tag or executed script.
2. A test in `apps/web` seeds an answered turn with `sources` `{ run: "run_01JA7Q…", dataMode: "de-identified sample", dataAsOf: "2026-10-06 04:12" }` and asserts the rendered table, the code block and the sources line text.
3. A test asserts that a turn with `sources: null` renders no sources line.
4. `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.

## Constraints

- Library parts only in the app; never restyle a library part in the app.
- Vocabulary (rule 9); never "import" or "sync" in the sources line (row 38).
- No demo conversation seeded in the running app (decision 6).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Producing answers (`assistant-connection`); proposals and plans in the conversation; streaming.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
