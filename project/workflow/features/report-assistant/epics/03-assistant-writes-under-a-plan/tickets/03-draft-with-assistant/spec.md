# Ticket 03 · Draft with assistant and the section being written

Feature: `report-assistant` · Epic: `03-assistant-writes-under-a-plan` · Size: M · Depends on: `03-assistant-writes-under-a-plan/01-plan-steps-for-sections`, `03-assistant-writes-under-a-plan/02-report-page-tools`

## Read first

- `docs/modules/03-report/report-assistant/brief.md` (the feature brief; its decisions bind this ticket)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 15)
- `.agents/skills/ui/SKILL.md`
- `.agents/skills/backend/SKILL.md`
- `docs/design/modules/03-report/brief.md` (v4): "Walkthrough and why" points 3 and 4, "States" (The Assistant is writing)
- `docs/design/mockups/report/Create-Empty.dc.html`, `Plan-Writing.dc.html`, `Plan-Done.dc.html`; `docs/design/mockups/analysis/Plan-Stopped.dc.html`
- `apps/web/src/pages/reports/SectionDetail.tsx`, `SectionList.tsx`, `SectionWriting.tsx`, `report-format.ts` (`sectionMeta`, `LATER`), `LaterTag.tsx`
- `apps/web/src/pages/analyses/askedBlock.ts`, `BlockList.tsx`, `BlockDetail.tsx` (how a block row and detail say what the Plan is doing to it), `apps/web/src/stores/assistant.ts` (`startAsking`, sending a command), `apps/web/src/shell/config` (`assistantEnabled`)
- `services/assistant/.agent/README.md`, `.agent/agents/assistant.md`, `.agent/skills/blocks/analysis-commentary/SKILL.md` (a writing skill to mirror), the command seeds (`0010_analysis_starters.sql`)

## Requirement

"Draft with assistant" works wherever the Editor draws it (the empty section, the section head): it is enabled, without "Later", when the Assistant is on, and absent when it is off. Pressing it opens the Conversation on the report and sends the Draft with assistant request for the section in view; it is a command of the catalog with the policy that proposes. The Assistant answers with a Plan, never by writing: it reads the report and the outputs of the run, then proposes one step of kind `section` per section it will write (every empty section when the report is empty, at most 8), each naming what it will use from the run. After Approve plan it writes one section per step with the page tools. While a step runs, the row of its section reads "Writing · step N of the Plan" and the section shows, above the text, "The Assistant is writing this section · step N of the Plan"; both go away when the step ends. What the Assistant knows about writing a section lives in a skill beside the block skills: the Source form and its three tokens, numbers always placed and never typed, only what the run offers, short executive prose that follows the intent of the template, a section it cannot fill honestly left for the person and said so, and a closing answer of two or three sentences that ends with its sources. "Ask to add", "Add section", "Key numbers" and "Save version" stay disabled with "Later".

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a new report and the Assistant on, "Draft with assistant" is enabled and shows no "Later"; with the Assistant off it is not on the page.
2. Given the press, then the Conversation shows a Plan card with one step per section it will write, each with "Section N", "Nothing changes until you approve.", Reject and Approve plan, and every section is still "Empty".
3. Given Approve plan, then while a step runs the row of its section reads "Writing · step N of the Plan" and the composer shows Stop; when it ends the section holds text with at least one number placed from the run and its head reads "Unsaved changes".
4. Given the Plan done, then the card shows every step done and the answer under it ends with a sources line; the report on the server is still empty.
5. Given Stop while a step runs, then the card reads "Stopped after step N of M" with Continue, the sections already written keep their text, and Continue resumes without a new Approve plan.
6. Given Reject on the Plan, then nothing is written.

## Constraints

- The row and the line reuse the Analysis way of saying what the Plan is doing to a block; the copy is the one above.
- No rule in code about which sections to draft: the skill and the Plan decide, the person approves.
- Knowledge goes in `.agent` files and the command seed; the skill index tests stay green.
- One standard with Analysis: reuse what Analysis already has (component, hook, tool shape, wording pattern); when it lives inside `pages/analyses`, move it to a shared place and keep Analysis working, never copy it.
- The Assistant gets nothing a person does not have: no endpoint, check or state that exists only for it.
- Vocabulary: Assistant, Conversation, Plan; never "chat". No protected health information, tool input, tool result or text in any log.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A proposal per section, Accept or Reject on a section, "Where the numbers come from" as a card.
- Saving what was written (issue #210).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
