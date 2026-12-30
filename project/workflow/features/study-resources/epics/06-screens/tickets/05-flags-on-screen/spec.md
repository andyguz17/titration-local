# Ticket 05 · Flags on the screens: who found them, Remove, Flag this step, Copy a review request

Feature: `study-resources` · Epic: `06-screens` · Size: M · Depends on: `06-screens/01-conversation-section`, `06-screens/02-question-steps`, `06-screens/03-week-lists`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, sections "Contract" and "Decisions from the briefing"
- `docs/modules/13-study/study-resources/brief.md` (written by ticket `01-design-and-decisions/02-briefs-roadmap-adr`)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/13-study/brief.md`
- `apps/web/README.md`, section "Study page"
- `apps/web/src/pages/study/` (every file) and `apps/web/src/services/assistant/assistant.contract.ts` (the Study types)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/proposal/project/Study-Question.dc.html`, `Study-Question-Flagging.dc.html`, `Main.dc.html`
- `apps/web/src/services/assistant/` (how the web calls the Assistant service)
- `packages/ui` (Segmented, fields, buttons, the notification the product uses for an action that fails)

## Requirement

On the page of a question: every flag of the question shows above the lanes, under the insights of the rules, with its urgency, its kind, the mark "Agent" or "By hand", why, who and when, and "Remove" (flags of rules have no Remove). "Flag this step" beside "Earlier step" opens a form in the place of the picked step, as the board `Study-Question-Flagging`: what is wrong in a few words (required, 80 characters), the kinds that exist in the period to pick from, the urgency (Watch at first), why (600 characters), "Save flag" and "Cancel". Saving leaves the flag by the person in session and shows it above; a failure tells the person and keeps what was typed. On the page of a Conversation: the rows of "Needs attention here" carry the mark of who found them, a flag of an agent or a person goes to its question, and "Copy a review request" beside Export copies a request for the connected agent that names this Conversation and tells it to read it, flag what has no flag and mark it reviewed; the button says "Copied" for a moment. The contract types and the service of the web gain the three actions.

## Acceptance

Observable statements; the validator checks them from the outside.

1. "Flag this step" opens the form in the page, with no modal; "Save flag" with a kind typed shows the flag above the lanes with "By hand".
2. "Remove" on it takes it away, and a reload does not bring it back.
3. The first page lists its kind in "Needs attention" with "By hand" while it exists.
4. "Save flag" with the first field empty saves nothing and says the field is needed.
5. "Copy a review request" puts on the clipboard a text that holds the id of the Conversation and `study_add_flag`.

## Constraints

- No modal, no popover for the form.
- The name of the person comes from the session, as the rest of the web takes it.
- An action that fails always tells the person.
- Words on screen and in files: Study, Conversation, question, step, view, calculation, SQL query, SQL view, flag. Never "turn", "cycle", "trace", "request", "chat", "resource" as a label on screen (the boards say "What it made and used").
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Editing a flag.
- A model reviewing from the web.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/web test`). No test asserts colours, borders, classes or copy.
- `pnpm --filter @titration/web check` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
