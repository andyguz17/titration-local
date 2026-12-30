# Ticket 02 · The bubble of answers, the tag and the waiting sentence

Feature: `assistant-question-box` · Epic: `01-question-box` · Size: S · Depends on: none

## Read first

- `docs/modules/01-conversation/assistant-question-box/brief.md` ("Answered", "The composer while a question waits", decision 16 in Design sources)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md`
- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- Boards `Studio-Publish-Answered.dc.html` (P10), `Studio-Topic-Tab.dc.html` (P12), `Way-Forward.dc.html` (C27), `Way-Forward-Second.dc.html` (C28); styles `.px-saidans`, `.px-need`
- `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (`AssistantQuestion`, `message-bubble.ts`), `composer/composer.tsx` (`ComposerFootnote`), `badge/`

## Requirement

`@helios/ui` exports three small parts the box and the conversation share:

- The bubble of answers: on the person's side, one neutral bubble that holds pairs of a question in the small grey type and its answer under it in the bubble's own type, with a hairline between one pair and the next. With one pair and no question line, the small line is the title of the box.
- The tag "Needs your answer": one line, text on a soft fill. The words are the part's own; no caller passes them.
- The waiting sentence for under the composer, given the position and the count: "The Assistant is waiting for your answer above · N of M"; with one question "The Assistant is waiting for your answer above", with no count. It is drawn with the existing `ComposerFootnote`; no caller can pass another sentence for that place.

## Acceptance

1. A story reproduces P10 (two pairs) and one reproduces P12 (one pair).
2. The bubble shows an answer of the person's own exactly as written.
3. The sentence for question 1 of 2 reads "The Assistant is waiting for your answer above · 1 of 2"; for 2 of 2 "· 2 of 2"; for a single question it has no " · " and no count.
4. The tag reads exactly "Needs your answer".
5. The three parts are exported from `packages/ui/src/index.ts`.

## Constraints

- Reuse the person's bubble classes (`message-bubble.ts`); no second bubble style.
- Tokens only, no shadow; looks are not tested.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The box (ticket 01) and anything in `apps/web` (ticket 04).
- The tag in the list of conversations and the orb in the top bar (`assistant-question-waiting-mark`); this ticket only makes the tag reusable.
- Removing `AssistantQuestion` or `PlanQuestion` (ticket 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
