# Ticket 01 · A sign of work from the click to the new version

Feature: `preview-eye-travel` · Epic: `03-adding-the-chosen` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 9, 10, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, points 15, 16 and 19 and Decision log v20
- `docs/modules/02-analysis/assistant-options-carousel/brief.md`, "Adding the chosen, in motion"
- `/home/andres/Helios/titration/.claude/workflow/features/options-add-feedback/handoff.md`, "Findings from the code": read, not reproduced; confirm the cause before fixing
- `gh issue view 778`
- `docs/design/mockups/conversation-first/project/Options-Adding.dc.html`
- `apps/web/src/shell/AssistantOptionsBox.tsx`, `apps/web/src/shell/AssistantConversation.tsx` (about line 90), `apps/web/src/shell/trace.ts`, `apps/web/src/stores/assistant.ts` (`answerOffer`, `markResumed`)

## Requirement

From the click on "Add the N chosen" or "Add all N" until the version is made, something says the choice is being added: first the box, its controls off and the pressed button busy, and from the moment it goes the work line "Adding the N chosen to the analysis". The work line of "Drawing more options", which is likely to fail for the same reason, works too.

## Acceptance

1. Given two ticked options, when the button is pressed, then every control of the box is off and the button is busy at once.
2. Between the click and the new version there is no moment with neither the busy box nor a running work line.
3. The line reads "Adding the 2 chosen to the analysis"; for "Add all 4", "Adding the 4 chosen to the analysis".
4. When the turn ends the line is the usual "Worked for …", and the conversation shows "You chose <names>" and the line of the version made.
5. Given an answer that cannot be sent, then the box stays, its controls on and its ticks kept, with "Not sent · the Assistant did not take your answer, try again".
6. Cancel shows "You cancelled the options" and never a line of adding.
7. When more options are asked for in the composer, the work line says "Drawing more options" while they are drawn.

## Constraints

- A turn that already has an answer and goes on working after a choice is running: the rule that a turn with an answer is not running is what hides the line today, and a test states it.
- Colours only through the tokens of the design system (`--series-2`, `--series-5`, `--series-4`), never hex values; both themes.
- With `prefers-reduced-motion: reduce` the colours are still and nothing travels, opens or folds.
- No test of looks: no assertion on colours, borders, shadows, timings or CSS classes. Tests are deterministic, with no wall-clock bound.
- No new dependency. Follow the structure of the workspace; anything new is stated in the report.

## Out of scope

- The Assistant service: no change there. What a reload finds (pending row 376).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that states the old behaviour is changed, not deleted without a replacement.
- `check` and `test` of every workspace touched are green (`pnpm --filter @titration/web …`, `pnpm --filter @helios/ui …`).
- READMEs that describe the changed behaviour are true again (AGENTS.md rule 13).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
