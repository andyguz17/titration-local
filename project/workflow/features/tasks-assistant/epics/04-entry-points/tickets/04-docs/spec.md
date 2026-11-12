# Ticket 04 · The decisions in the Tasks brief and the roadmap

Feature: `tasks-assistant` · Epic: `04-entry-points` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 6, 9, 16, 19)
- `/home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/brief.md` (decisions and "Contract") (the eight decisions)
- `docs/design/modules/07-tasks/brief.md` ("Walkthrough and why" point 8, "States", "Agent interactions", "Action catalog (tasks)", "Decision log")
- `docs/modules/07-tasks/tasks-assistant/brief.md`
- `ROADMAP.md` (lines about Tasks; "how this file is kept" at the end)
- `docs/design/05-pending.md` rows 195 and 196 (already written; do not renumber)

## Requirement

The repository says what was decided on 2026-11-12:

- `docs/design/modules/07-tasks/brief.md`: a new brief version with a Decision log entry dated 2026-11-12 carrying the eight decisions; "Agent interactions", "Action catalog (tasks)" and "States" agree with them: the catalog is list, get and add a note (does it), create and update (after one confirmation, or directly for an explicit wording fix), no `propose_tasks` or `propose_task_edit`, no status tool; the card is the generic confirmation of a Plan; the state "Waiting in the conversation" no longer puts a sentence on the page; pending rows 195 and 196 are named.
- `docs/modules/07-tasks/tasks-assistant/brief.md`: Outcome, Scope, Behaviour, States, Contracts and Scenarios agree with the decisions (no seeded tasks in the scenarios, no waiting sentence, no `propose_*` tools, For fixed to the person).
- `ROADMAP.md`: the Tasks page line moves from Now to Shipped with its date and pull request #204; the Assistant on tasks leaves "Later · Tasks depth" and enters Now as this feature on `feat/tasks-assistant`; "Last updated" says so.

## Acceptance

1. The Tasks design brief has a Decision log entry dated 2026-11-12 and no sentence stating that the page says "N tasks waiting in the conversation" as current behaviour.
2. Neither brief presents `propose_tasks` or `propose_task_edit` as tools to build.
3. `ROADMAP.md` lists the Tasks page under Shipped with #204 and the Assistant on tasks under Now.

## Constraints

- English; facts and rules only, no session notes (the repo holds no workflow).
- Do not edit the artboards or the canvas: rows 195 and 196 track that.
- Words (rule 9): Assistant, Conversation, Plan, Organization; never "chat", "tenant"; "Task" only for people's tasks.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any code.
- A release note or a version.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- The artboard check and the docs checks of the pre-push skill that apply to changed docs are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
