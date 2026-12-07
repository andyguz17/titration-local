# Ticket 03 · Suggestions of what to ask next

Feature: `conversation-page` · Epic: `01-ui-parts` · Size: S · Depends on: none

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Behaviour", The answer; "Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Settled by logic", Suggestions) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/01-ui-parts/epic.md` (S3, "Notes for the tickets")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md` (inferred states)
- `docs/design/modules/01-conversation/brief.md`, "Patterns fixed here" (Shape of an answer)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Quick-Fact.dc.html` (three suggestions), `Cannot-Answer.dc.html` (two) and `conversation-first.css` (`.cv-next`, `.cv-q`; where a class is defined more than once the last rule counts)
- `packages/ui/src/icons/` (`AgentSparkIcon`), `packages/ui/src/components/button/`, `packages/ui/src/index.ts`, `packages/ui/README.md` ("Assistant parts")

## Requirement

`@helios/ui` gains the group of suggestions the artboards draw under an answer, `Suggestions`, in `packages/ui/src/components/suggestions/`. It is a group with the accessible name "You could ask next" that shows the texts it is given as pill buttons, each with the spark icon before its text. Pressing one calls back with its text. It never shows more than three: given more, it shows the first three. Given none, it draws nothing at all, not an empty group.

## Acceptance

1. `Suggestions` is exported from `@helios/ui`.
2. Storybook has the story "Assistant/Suggestions › Default" (`Default`): a group named "You could ask next" with three buttons, in order "How many of them left with a test still pending?", "Split it by hospital", "Compare with Q2", each with an icon before its text. Pressing one reports the pick, with its text, in the Actions panel.
3. Storybook has the story "Assistant/Suggestions › Two" (`Two`): the buttons "Show contamination by unit" and "Create a task to add the collector to the data".
4. Given more than three texts, exactly the first three are shown. A unit test named `Suggestions > shows at most three` covers it.
5. Pressing a suggestion calls back once with that suggestion's text. A unit test named `Suggestions > calls back with the text of the one picked` covers it.
6. Given no texts, nothing is rendered. A unit test named `Suggestions > draws nothing when there are none` covers it.
7. Each suggestion is a button reachable with the keyboard, with the focus ring. Both stories render in light and dark; no file under `packages/ui/src/components/suggestions/` contains a hex colour.
8. `packages/ui/README.md` ("Assistant parts") and the component table of `.agents/skills/ui/SKILL.md` name `Suggestions`.
9. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- Library conventions: `suggestions.tsx`, `suggestions.stories.tsx`, `suggestions.test.tsx` in the folder; `data-slot` on the parts; export from `packages/ui/src/index.ts`.
- The group's name is exactly "You could ask next". The texts of the suggestions are the consumer's; the component does not shorten, reword or sort them.
- At most three is a rule of the brief, kept by the component whatever it is given.
- The icon is decoration: hidden from assistive technology; the button's name is its text.
- Colours only from the theme contract; no hex. The `cv-*` stylesheet is the visual reference; there is no design-system `preview.html` for this part, so no fidelity fixture is required; say so in the report.
- Rule 20: the tests guard the three rules above, not markup or copy.
- Rule 9: the Assistant, a Conversation, a Plan; never "chat". Rule 10: only what the artboards draw; anything else is tagged `inferred` (ADR 0012).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Reading suggestions from a turn, showing them only under the last answer and sending the one picked (`04-the-whole-answer/01-suggestions-under-the-answer`).
- The Assistant proposing them (`02-assistant-in-a-conversation/03-suggestions-in-a-turn`).
- The suggestions list of the code editor, which is another part. Any change in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and says that no fidelity fixture applies.
